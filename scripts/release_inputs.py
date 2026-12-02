"""Prepare hash-verified compiler inputs from an explicit desktop allowlist."""

import ast
import configparser
import hashlib
import json
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from importlib.metadata import distribution
from pathlib import Path, PurePosixPath

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

FORBIDDEN = {
    "tests",
    "server",
    "backend",
    "profiles",
    "__pycache__",
    ".git",
    "sources",
    "review",
    "references",
    "mockups",
    "generated_images",
    "design-v1",
}


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def safe_file(root, relative):
    rel = PurePosixPath(relative)
    if (
        rel.is_absolute()
        or ".." in rel.parts
        or "\\" in relative
        or str(rel) != relative
        or set(rel.parts) & FORBIDDEN
    ):
        raise ValueError(f"Недопустимый путь сборки: {relative}")
    path = root / relative
    if not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Нет входного файла: {relative}")
    if any(p.is_symlink() for p in (path, *path.parents) if p != root.parent):
        raise ValueError(f"Символическая ссылка в наборе сборки: {relative}")
    return path


def source_version(root):
    tree = ast.parse((root / "src/ritm/__init__.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "__version__" for t in node.targets
        ):
            value = ast.literal_eval(node.value)
            if (
                not isinstance(value, str)
                or len(value) > 40
                or not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", value)
            ):
                break
            return value
    raise ValueError("Не найдена версия приложения")


def selected_files(root, spec):
    selected = {}
    for group, suffix in (("python", ".py"), ("qml", ".qml")):
        expected = set(spec[group])
        if len(expected) != len(spec[group]):
            raise ValueError("Повтор в списке сборки")
        actual = {p.relative_to(root).as_posix() for p in (root / "src").rglob("*" + suffix)}
        if actual != expected:
            raise ValueError(f"Обновите allowlist {group}: {sorted(actual ^ expected)}")
    for key in ("python", "qml", "qml_images"):
        for rel in spec[key]:
            if key == "qml_images" and (
                not rel.startswith("src/ritm/qml/") or Path(rel).suffix not in (".png", ".jpg")
            ):
                raise ValueError("Неизвестный ресурс QML")
            if not rel.startswith("src/"):
                raise ValueError("Исходник вне src")
            selected[rel] = safe_file(root, rel)
    for rel in spec["pet_fallbacks"]:
        if not rel.startswith("assets/pets/") or not rel.endswith(".jpg"):
            raise ValueError("Недопустимый fallback")
        selected["src/ritm/" + rel] = safe_file(root, rel)
    for rel in spec["asset_manifests"]:
        path = safe_file(root, rel)
        data = json.loads(path.read_text(encoding="utf-8"))
        selected["src/ritm/" + rel] = path
        if "clips" in data:
            files = {f["file"] for clip in data["clips"].values() for f in clip["frames"]}
            files.update(data["static_frames"].values())
            prefixes = ("frames/",)
        else:
            files = {f["file"] for f in data["assets"]}
            prefixes = ("sprites/", "terrain/", "transitions/", "decor/", "icons/")
        for item in files:
            if not item.startswith(prefixes) or not item.endswith(".png"):
                raise ValueError("Неизвестный ресурс манифеста")
            source = (PurePosixPath(rel).parent / item).as_posix()
            selected["src/ritm/" + source] = safe_file(root, source)
    return selected


def runtime_dependencies(root, copilot_version):
    project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    requirements = list(project["dependencies"]) + project["optional-dependencies"]["copilot"]
    lock = tomllib.loads((root / "uv.lock").read_text(encoding="utf-8"))
    versions = {}
    for package in lock["package"]:
        if "version" not in package:
            continue
        versions.setdefault(canonicalize_name(package["name"]), set()).add(package["version"])
    found, expanded, pending = {}, set(), [Requirement(r) for r in requirements]
    while pending:
        req = pending.pop()
        name = canonicalize_name(req.name)
        dist = found.get(name) or distribution(req.name)
        if not req.specifier.contains(dist.version) or dist.version not in versions.get(
            name, set()
        ):
            raise ValueError(f"Окружение не соответствует uv.lock: {name}")
        found[name] = dist
        key = (name, frozenset(req.extras))
        if key in expanded:
            continue
        expanded.add(key)
        for raw in dist.requires or ():
            child = Requirement(raw)
            if child.marker is None or any(
                child.marker.evaluate({"extra": extra}) for extra in ("", *req.extras)
            ):
                pending.append(child)
    if found["github-copilot-sdk"].version != copilot_version:
        raise ValueError("Не та версия Copilot SDK")
    return found


def copy_file(source, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)


def schema_versions(root):
    result = {}
    for key, name in (("tasks", "sqlite"), ("garden", "garden")):
        module = ast.parse((root / f"src/ritm/storage/{name}.py").read_text(encoding="utf-8"))
        versions = [
            ast.literal_eval(node.value)
            for node in module.body
            if isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "SCHEMA_VERSION" for t in node.targets)
        ]
        if len(versions) != 1 or type(versions[0]) is not int or versions[0] < 1:
            raise ValueError("Не определена версия схемы базы")
        result[key] = versions[0]
    return result


def prepare(root, parent, *, extra_files=None, extra_notices=None):
    root, parent = Path(root).resolve(), Path(parent).resolve()
    parent.mkdir(parents=True, exist_ok=True)
    spec = json.loads((root / "packaging/desktop-inputs.json").read_text(encoding="utf-8"))
    selected = selected_files(root, spec)
    for target, source in (extra_files or {}).items():
        selected[target] = safe_file(root, source)
    dependencies = runtime_dependencies(root, spec["copilot_version"])
    version = source_version(root)
    with tempfile.TemporaryDirectory(prefix=".preparing-", dir=parent) as temporary:
        stage = Path(temporary)
        for rel, source in selected.items():
            copy_file(source, stage / rel)
        for rel in (
            "pyproject.toml",
            "uv.lock",
            "packaging/desktop-inputs.json",
            "scripts/build_linux.py",
            "scripts/release_inputs.py",
            "scripts/check_prepared.py",
            "scripts/install_launcher.py",
            "scripts/install_linux.py",
        ):
            copy_file(safe_file(root, rel), stage / "build-info" / rel)
        for rel, source in (extra_notices or {}).items():
            copy_file(source, stage / "THIRD_PARTY" / rel)
        notices, missing = {}, []
        for name, dist in sorted(dependencies.items()):
            licenses = []
            for item in dist.files or ():
                parts = Path(str(item)).parts
                if ".." in parts or not any(
                    part.upper().startswith(("LICENSE", "COPYING", "NOTICE", "AUTHORS"))
                    for part in parts
                ):
                    continue
                source = Path(dist.locate_file(item))
                if not source.is_file() or source.is_symlink():
                    continue
                target = Path("THIRD_PARTY") / name / str(item)
                copy_file(source, stage / target)
                licenses.append(target.as_posix())
            if not licenses:
                missing.append(name)
            notices[name] = {
                "version": dist.version,
                "license_expression": dist.metadata.get("License-Expression"),
                "license": dist.metadata.get("License"),
                "files": licenses,
            }
        for rel in extra_notices or {}:
            notices.setdefault(rel.split("/")[0], {"files": []})["files"].append(
                "THIRD_PARTY/" + rel
            )
        (stage / "THIRD_PARTY").mkdir(exist_ok=True)
        tools = {
            name: distribution(name).version
            for name in (
                "Nuitka",
                "ordered-set",
                "zstandard",
                "packaging",
                *(("patchelf",) if sys.platform == "linux" else ()),
            )
        }
        locked = tomllib.loads((root / "uv.lock").read_text(encoding="utf-8"))["package"]
        for name, value in tools.items():
            if not any(
                canonicalize_name(p["name"]) == canonicalize_name(name)
                and p.get("version") == value
                for p in locked
            ):
                raise ValueError(f"Сборочный инструмент не соответствует lock: {name}")
        pins = {n: d.version for n, d in dependencies.items()} | tools
        (stage / "build-info/requirements.txt").write_text(
            "".join(f"{n}=={v}\n" for n, v in sorted(pins.items()))
        )
        instructions = "WINDOWS.md" if sys.platform == "win32" else "LINUX.md"
        copy_file(safe_file(root, "packaging/" + instructions), stage / "README_BUILD.md")
        copy_file(safe_file(root, "LICENSE"), stage / "LICENSE")
        (stage / "THIRD_PARTY/index.json").write_text(
            json.dumps(notices, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        # SDK resolves the CLI relative to copilot/client.py, not through Nuitka data.
        cli_name = "copilot.exe" if sys.platform == "win32" else "copilot"
        sdk = dependencies["github-copilot-sdk"]
        for name in (cli_name, "VERSION"):
            source = Path(sdk.locate_file("copilot/bin/" + name))
            if not source.is_file() or source.is_symlink():
                raise ValueError("В SDK отсутствует bundled Copilot CLI")
            copy_file(source, stage / "vendor/copilot/bin" / name)
        config = configparser.ConfigParser()
        config.read(root / "pysidedeploy.spec")
        config["app"]["project_dir"] = "."
        config["app"]["input_file"] = "src/main.py"
        config["app"]["exec_directory"] = "output"
        config["qt"]["qml_files"] = ",".join(spec["qml"])
        config["qt"]["modules"] = ",".join(spec["qt_modules"])
        plugins = list(spec["qt_plugins"])
        if sys.platform.startswith("linux"):
            plugins.append("platforminputcontexts")
        config["qt"]["plugins"] = ",".join(plugins)
        import shlex

        args = [
            "--noinclude-qt-translations",
            "--output-filename=ritm.bin",
            "--static-libpython=no",
            "--jobs=4",
            "--disable-ccache",
            "--include-package=copilot",
            "--include-package-data=tzdata",
            "--include-module=keyring.backends.SecretService",
        ]
        # Only the SDK version is queried explicitly at runtime. Dependency closure
        # also contains build-only helpers (e.g. pycparser) that Nuitka does not
        # include; requesting their metadata makes standalone analysis fail.
        args.append("--include-distribution-metadata=github-copilot-sdk")
        config["nuitka"]["extra_args"] = shlex.join(args)
        if sys.platform == "linux":
            with (stage / "pysidedeploy.spec").open("w", encoding="utf-8") as output:
                config.write(output)
        revision = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True
        )
        dirty = subprocess.run(
            ["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True
        )
        files = {
            p.relative_to(stage).as_posix(): {
                "sha256": digest(p),
                "size": p.stat().st_size,
                "executable": bool(p.stat().st_mode & 0o111),
            }
            for p in sorted(stage.rglob("*"))
            if p.is_file()
        }
        report = {
            "format": 1,
            "version": version,
            "schemas": schema_versions(root),
            "target": f"{sys.platform}-{platform.machine()}",
            "python": platform.python_version(),
            "tools": tools,
            "dependencies": {n: d.version for n, d in sorted(dependencies.items())},
            "revision": revision.stdout.strip() if revision.returncode == 0 else None,
            "worktree_dirty": bool(dirty.stdout),
            "license_review_required": missing,
            "application_license_review_required": False,
            "files": files,
        }
        raw = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
        (stage / "inputs.json").write_text(raw, encoding="utf-8", newline="\n")
        identity = hashlib.sha256(raw.encode()).hexdigest()
        destination = parent / f"ritm-{version}-{report['target']}-{identity[:12]}"
        if destination.exists():
            verify(destination)
            if (destination / "inputs.json").read_text(encoding="utf-8") != raw:
                raise ValueError("Конфликт подготовленного набора")
        else:
            shutil.copytree(stage, destination)
        verify(destination)
        return destination


def verify(folder):
    folder = Path(folder).resolve()
    raw = (folder / "inputs.json").read_text(encoding="utf-8")
    if not folder.name.endswith(hashlib.sha256(raw.encode()).hexdigest()[:12]):
        raise ValueError("Изменён манифест подготовленного набора")
    report = json.loads(raw)
    if report.get("format") != 1 or type(report.get("files")) is not dict:
        raise ValueError("Неизвестный формат набора сборки")
    expected = set(report["files"]) | {"inputs.json"}
    actual = {
        p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() or p.is_symlink()
    }
    if actual != expected:
        raise ValueError("Набор сборки изменён: лишние или отсутствующие файлы")
    for rel, record in report["files"].items():
        path = safe_file(folder, rel)
        if (
            digest(path) != record["sha256"]
            or path.stat().st_size != record["size"]
            or bool(path.stat().st_mode & 0o111) != record["executable"]
        ):
            raise ValueError(f"Изменён входной файл: {rel}")
    return report

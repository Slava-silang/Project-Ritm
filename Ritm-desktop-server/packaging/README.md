# Набор для финальной компиляции Linux desktop

Сначала воспроизвести окружение исходного проекта:

    uv sync --locked --group packaging --extra copilot

Подготовить и проверить входные файлы без компиляции:

    .venv/bin/python scripts/build_linux.py --prepare-only

Команда печатает build/prepared/ritm-VERSION-linux-ARCH-HASH. inputs.json содержит
SHA-256/размер/execute bit каждого файла, версии runtime/build dependencies,
версию приложения и Git revision/dirty flag. В набор входят явно перечисленные
Python/QML/изображения темы, только referenced PNG из пяти manifest, fallback JPG,
неизменённый Copilot CLI из закреплённого SDK и доступные notices зависимостей.
Профили/БД/тесты/сервер/макеты/исходники художника туда не копируются.

Проверить запуск и изображения из подготовленного набора с временным профилем:

    .venv/bin/python scripts/check_prepared.py build/prepared/ИМЯ

Затем проверить команду компилятора без запуска Nuitka (путь взять из вывода):

    .venv/bin/python scripts/build_linux.py --prepared build/prepared/ИМЯ --dry-run

Затем компилировать тот же проверенный набор:

    .venv/bin/python scripts/build_linux.py --prepared build/prepared/ИМЯ

Или запустить подготовку + компиляцию одной командой:

    .venv/bin/python scripts/build_linux.py

Внутри набора build-info/requirements.txt фиксирует установленные версии для
ЭТОЙ платформы/Python; uv.lock и pyproject.toml сохранены для сверки, но не являются
проектом для editable install внутри snapshot. Компилировать существующим
окружением проекта; при смене dependency/Python/platform переподготовить набор.
Посторонние/изменённые файлы и несовпадающие версии останавливают сборку.
SHA-256 — проверка целостности, не подпись установщика.

pyside6-deploy получает отдельную рабочую копию только src с selected ресурсами.
Его правки spec и output не меняют frozen inputs. Рабочая папка остаётся в build
для диагностики. Copilot CLI копируется отдельно с исходными правами; SDK/version
metadata/tzdata/SecretService и Qt Network включены в конфигурацию. CLI не
запускается при подготовке, настоящие аккаунты и личные каталоги не читаются.
После компиляции проверяются ресурсы/запрещённые пути и smoke в temporary profile.
Новая папка/архив в dist имеют content ID, прежняя поставка не удаляется.

После настоящей компиляции проверить запуск на чистом Linux без Python/Qt,
сохранение профиля при обновлении и восстановление резервной копии.
Windows требует отдельной сборки и проверки. Перед публикацией проверить
THIRD_PARTY/index.json: license_review_required отмечает пакеты без найденного
текста лицензии. Лицензия приложения и права на графику не выбираются автоматически.
Сборка не публикует релиз и не создаёт цифровую подпись установщика.

Если worktree_dirty=true, набор содержит текущие незакоммиченные runtime-файлы.
Они заморожены хешами, но перед публичной сборкой надо отдельно сохранить работу
и подтвердить состав. Ресурсы не редактируются и не перекодируются подготовкой.

> Архив на 2 декабря 2026. Историческая запись, не текущая инструкция.
> Актуальная навигация: [документация](../../README.md).

# Автономный комплект сборки — 30 ноября 2026

Основной путь: `Ritm-desktop/`. Это самостоятельный проект с кодом и ресурсами,
а не результат компиляции. Ничего не опубликовано.

## Итоговый состав

499 файлов, 42 483 685 байт: src, используемые assets, три scripts
(build_linux/release_inputs/check_prepared), packaging/README.md и явный
allowlist desktop-inputs.json, pyproject.toml, uv.lock, pysidedeploy.spec,
.python-version, .gitignore, .gitattributes и README.md.

Физический список побайтно учтён в /tmp/ritm-desktop-checks/source-inventory.json.
Он совпал с множеством runtime inputs + явным списком технических файлов:
лишних и недостающих файлов 0. Все ресурсы выбраны по manifest/allowlist,
внутренние импорты разрешаются. Пустые package __init__ нужны Python и сохранены.
Тесты, документация общего проекта, probes, Dockerfile.smoke, build/dist,
кеши, БД/профили, сервер и неиспользуемая графика в итоговой папке отсутствуют.

## Отделение серверной синхронизации

Удалены sync_*/_sync_wire, Sync mixins и вызовы capture при изменении задач,
календаря, категорий и повторов. Нет аккаунтов Ритма, сетевого транспорта,
очередей отправки, протокола, merge/inbound/outbound processing.

Исторические таблицы v25 сохраняются в static storage/database_compat.py
для прежних профилей/проверки резервных копий. Он содержит DDL, перенос формата
старой таблицы и очистку staged backup; серверные данные не интерпретирует,
не передаёт, не объединяет и не создаёт новые intents. Схема не понижается.
Чтение ранее сохранённых названий архивных календарных блоков перенесено в
локальный CalendarArchiveMixin. Прежние профили не переписывались на месте.

ChatGPT/Copilot/Ollama/Gmail и GitHub Releases — desktop-подключения, сохранены.
Локальные OAuth callbacks и fsync не являются серверной синхронизацией.

## Проверки

- Ruff check/format: 92 Python-файла, passed.
- Internal imports: missing 0; все runtime модули достижимы от entry points,
  кроме необходимых package __init__.
- Основной набор calendar/recurrence/backup/profile: 46 passed, 4 сценария
  включения серверной синхронизации исключены (59,51 с).
- Расширенный набор SQLite/trash/calendar/focus/garden/Pomodoro/attachments/UI:
  124 passed, 1 failed (223,00 с). Failure — test_task_ui[True], явно пытающийся
  импортировать удалённый sync_intents для --capture. Это не зелёный полный
  запуск. Отдельно автономный test_task_ui: 15 passed, 1 capture-case deselected
  (19,86 с); эти 15 повторяются в расширенном наборе и не складываются с ним.
- Изначальные шесть GUI failures после отделения исправлены: CalendarView
  требовал local title reader из удалённого mixin. Финальные core проверки выше.
- Старый v25 профиль создан общим приложением, открыт автономным TaskStore,
  backup/inspect/restore прошли, задачи/повтор/событие сохранены, cloud APIs absent.
- uv lock --check --offline: 33 packages. Runtime версии сохранены; инструменты
  pytest/ruff и их отдельные зависимости исключены из lock; packaging явно в build group.
- Wheel собран offline: 490 entries. Все выбранные package-файлы побайтно
  совпадают с исходниками; sync modules/tests/docs/профили в wheel отсутствуют.
- Qt из wheel и frozen inputs прочитал все 359 изображений, 98 garden sprites,
  три companion animations. Isolated source smoke и pyside6-deploy dry-run passed.
- Prepare: 524 файла. Финальный проверенный набор вынесен из исходной папки в
  /tmp/ritm-desktop-checks/prepared/ritm-0.1.0-linux-x86_64-01c445ce4c37.

Логи, тестовый harness и wheel сохранены вне релизного комплекта в
/tmp/ritm-desktop-checks. Изменение fixture helper относится только к именам
исторических DDL-констант, перенесённых в database_compat; поведенческие
assertions не ослаблялись. Сеть реальных аккаунтов, пользовательский профиль
и платные запросы не использовались; для обновления lock потребовался PyPI.

Полный Nuitka binary после отделения не собирался; чистый Linux, Windows,
native UI, установка/обновление T30a и аудит безопасности не заявлены.
Лицензия собственного проекта пока не выбрана. Архивы сборки/копии исходников
надо получать из Ritm-desktop; общим src его больше не перезаписывать.

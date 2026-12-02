> Архив на 2 декабря 2026. Историческая запись, не текущая инструкция.
> Актуальная навигация: [документация](../../README.md).

# После первого релиза — 2 декабря 2026

P00 завершён: согласованные требования в POST_RELEASE_01.md, новая вводная
SPEC.md и P00–P08 TASKS.md. Коммит требований 35ff652. Эта передача сохраняется
отдельным docs-коммитом. Runtime/сборки этим шагом не изменялись.

Решения: сохраняем существующий вход ChatGPT и Ollama; API-ключи на сеанс
либо в vault ОС. Copilot/Gmail удаляются следующим этапом; Claude не добавляется.
Ручной файл/текст внешней модели + переносимый skill: создание и изменение
существующих задач через валидацию/preview/подтверждение. Плагины первого этапа —
предметы сада/компаньоны/темы/совместимые API в виде данных, без стороннего кода;
программные расширения возможны позднее с отдельной границей доверия.

Обновления: именно загрузка/установка после подтверждения, подпись/целостность,
свой platform/arch, теги vX.Y.Z-linux-x64 и vX.Y.Z-windows-x64. Удаление программы
отдельно от профиля; подтверждённая полная очистка включает свои известные копии
и подключения, общий вход других Codex/ChatGPT приложений не затрагивается.

ISSUE1 сейчас у пользователя вход проходит: наблюдение, причина не установлена;
не переделывать OAuth без воспроизведения. ISSUE2 уточнён: «недостаточно места»
при размещении задачи, требуется самостоятельный ручной план без ИИ/draft.
Текущий updater по коду — только latest/открыть страницу, не установщик;
в PlanningController edit зависит от существующего draft. Это факты исходников,
не воспроизведение причин пользовательских сбоев. Секреты/профили не читались,
сетевых входов/платных запросов/установок/очистки данных не было.

Проверки шага: все ISSUE/OFFER отражены в плане, сверены ответы пользователя,
git diff --check passed. Изменения только документационные; runtime tests не
запускались. Прежнее пользовательское форматирование TASKS.md и assets/theme_*
сохранено вне коммита. Следующее действие: P02 — воспроизвести отсутствие
ручного пути и ошибку вместимости на временном профиле, согласовать правила
конфликтов/рабочих часов при необходимости, реализовать ручной draft независимо
от адаптера. Затем P03 → P04/P05 → P06/P07 → P08. Критерии POST_RELEASE_01.md.

# Пересозданный автономный репозиторий — 30 ноября

Текущая папка автономного клиента — Ritm-Decktop, отдельный вложенный Git.
Ritm-desktop удалён пользователем; его содержимое не восстанавливается.
JPG cat/dog/dragon удалены намеренно: исключены из offline allowlist и wheel.
Статичные кадры и анимации компаньонов берутся из PNG manifests.
Инструкции: packaging/LINUX.md и packaging/WINDOWS.md; prepare выбирает
документ текущей ОС. Общий helper перенесён в root/оба desktop-комплекта,
Linux-инструкция в root/full также переименована. PROJECT_LAYOUT.md актуализирован.
Guard использует Ritm-Decktop и проверяет JSON по содержимому, сохраняя
обнаружение реального drift; форматирование пользовательских manifests сохранено.

Коммиты: автономный 3dda945, основной b6a455e. Документация — отдельная передача.
55 packaging/installer/guard tests passed (7,61 с в первом прогоне; финальный
повтор после добавления контроля Linux-инструкции также passed).
Guard: 512 full / 485 offline. Prepare-only: 51b240fc5bd1, 526 файлов,
JPG отсутствуют, README_BUILD совпадает с LINUX.md. Qt: 356 изображений,
сад/три анимации и isolated smoke passed; dry-run passed. Ruff/diff passed.
Новая полная компиляция/Windows этим шагом не выполнялись; прежний готовый
архив сохранён. Следующее действие — продолжить открытые условия Linux-релиза
ниже, а следующую сборку запускать из Ritm-Decktop.

Пользовательские удаления старой папки, очистка tests/docs во вложенном Git,
новые dotfiles, README и исходники тем сохранены вне наших коммитов.

# Linux release candidate — 30 ноября 2026

Автономный Linux x86_64 собран и проверен. Итог:
`Ritm-desktop/dist/ritm-0.1.0-linux-x86_64-a9629004aaf5.tar.gz`,
208450691 байт; рядом SHA-256. Лицензия MIT, © 2026 Slava-silang,
подтверждена пользователем и включена в root/оба клиента/поставку.
Полный отчёт и контрольные суммы: [LINUX_BUILD_REPORT.md](../../reports/LINUX_BUILD_REPORT.md).

Исправлена реальная ошибка CLI-установщика: локальный импорт создавал
__pycache__ до проверки inventory. Исправление в root/обоих клиентах;
регрессия воспроизведена и закрыта. Код/лицензии/тесты — `d0cf895`;
документация фиксируется отдельным коммитом передачи Linux-кандидата.
Исправлен путь dev-фикстуры сада в тесте, runtime сада не менялся.

Проверки: широкий offline набор 979 passed/1 failed/7 deselected, затем
весь исправленный garden_scene 18 passed; итоговая упаковка/установщик
52 passed; native X11 задачи/повторы/restart 2 passed. Подготовленные 359
изображений/три анимации/QML passed. Реальная установка/повтор/custom profile,
удаление ярлыка/папки тестовой программы, безопасный отказ схемы=999,
перенос с кириллицей, native binary, TXT/PDF и чистый Ubuntu 24.04 без
Python/Qt/исходников/сети passed. На инструментированной QML-копии — compiled
CRUD/subtasks/regular/calendar/focus/garden/theme/backup и persisted SQLite.

Все 3791 файла архива сверены с inventory/исходным bundle; запрещённых файлов
и совпадений с известными шаблонами секретов нет. Повторный поиск: 516 файлов
desktop и 2548 Git blob, 0 кандидатов. Ограниченный source security scan завершён
без подтверждённых находок. pip-audit 2.10.1: 26 runtime distributions,
0 известных alerts/0 skipped; Qt/native этим результатом не покрываются.
Guard 512 full / 488 offline; Ruff/format/diff собственных изменений passed.

T30a/T31 не объявлены завершёнными. До стабильной публикации: разобрать Qt
6.12.0 advisories (PySide6 6.12.1 пока недоступен), завершить сторонние лицензии
и условия распространения, проверить настоящие N→N+1/миграции/откат и полную
ручную приёмку/фоновые измерения. Ubuntu 24.04/glibc 2.39 проверена;
ELF требует как минимум GLIBC 2.38, старые дистрибутивы/Wayland не проверены.
Следующее действие — закрывать эти условия, не начинать сервер и не публиковать
автоматически. Реальные аккаунты/платные запросы не использовались.
Чужие .gitignore, README desktop и исходники тем сохранены вне коммитов.

# Windows x64 — T32

Собран автономный `Ritm-desktop` из текущей ветки `codex/calendar-events`
на основе `4bf36dd`. Отдельные сценарии Nuitka и Inno Setup находятся в
`Ritm-desktop/scripts/` и `Ritm-desktop/packaging/windows/`. Инструкция —
`Ritm-desktop/packaging/WINDOWS.md`. Общие исправления атомарной записи и
платформенные адаптеры перенесены в корень и оба desktop-комплекта.
`check_desktop_variants.py` прошёл (512 full / 488 offline).

Локальная проверка Windows Credential Manager прошла со случайной тестовой
записью, включая имитацию ошибки хранилища. Gitleaks 8.30.1 проверил текущие
доступные исходники и 160 коммитов, совпадений нет. У Qt 6.12.0 есть
известные уязвимости. На момент Windows-сборки лицензия кода ещё не была выбрана; MIT
подтверждён позднее, см. текущую запись выше.

Артефакты лежат в `Ritm-desktop/dist/` с идентификатором `e19b5cff60c7`.
Проверены переносимость, запуск, установка, повторная установка и удаление
с сохранением изолированного профиля. Отдельный ZIP содержит скрипт очистки.
Обновление с отличающейся сборки и несовместимые схемы заблокированы.
Следующие условия T32 — чистая Windows и безопасное обновление между
версиями. Перед распространением требуется закрыть замечания Qt и лицензии.
[Отчёт](../../reports/WINDOWS_BUILD_REPORT.md). Код упаковки зафиксирован в `b6e2611`.

# Регулярные задачи вверху — T12c

30 ноября: по прямому запросу пользователя текущие незавершённые регулярные
задачи идут в начале рабочего списка, группа «Регулярные», перед deadline
группами. Completed остаются completed, future скрыты прежним хранилищем;
поиск/категории/фильтр состояния работают как раньше. Обычные задачи сохраняют
взаимный порядок. query_tasks принимает regular_ids, controller получает их из
repeatDays текущих row views; новых полей БД/миграций/ресурсов нет.

Изменены domain/task_list.py и ui/tasks.py в root, Ritm-desktop и
Ritm-desktop-server; test_task_navigation.py и ui_recurrence_scenario.py,
SPEC/TASKS/TESTING/STATUS. 28 tests passed (32,85 с) в полной реализации,
включая capture=False/True GUI, rollover и restart. Offline: 27 passed/1 sync capture case deselected (23,32 с). Ruff/format/diff и variants guard passed.
Временные профили, Linux offscreen; native UI/Windows/новый binary не проверены.
Checkpoint: «fix: show active recurring tasks before deadline groups».
Следующее действие после этой пользовательской правки — продолжить T30/T30a3
(backup/миграции/откат/автозапуск и реальная сборка), не начинать сервер.

# Выпуск — T30a2: установка и same-schema update

30 ноября: install_linux.py копирует проверенную локальную поставку в
$XDG_DATA_HOME/ritm/program/versions/<version-hash>, сохраняет старые версии,
создаёт стабильный shell launcher и меню. До активации проверяет SHA-256/
точный состав/архитектуру/версии схем, место, скопированный payload; staging
на том же FS. Flock запрещает параллельные установки. Файлы/директории
синхронизируются перед atomic current switch; ошибка регистрации возвращает
прежнюю точку запуска. Новый код сам не выполняется. Launcher разрешает current
в реальную version path до exec, чтобы не смешивать ресурсы версий.

Профиль не переписывается: immutable read-only PRAGMA user_version, отказ при
открытом Ритме/WAL/pending restore/несовпадающей схеме. Default профиль либо
явный --profile; запуск закрепляет тот же путь, молчаливая смена запрещена.
Схемы задач/сада добавлены в inputs.json через AST без импорта модулей.
Оба stdlib install helpers доставляются в новый bundle и разрешены как .py
исключения; исходники самого приложения остаются запрещены в standalone.
Общие scripts/config перенесены в ОБА desktop; runtime-код не менялся.

57 targeted tests passed (5,77 с), /tmp/ritm-install-release-check.log:
initial/retry/N→N+1 synthetic payloads, настоящие временные tasks v25/garden v7/
материалы, сохранность bytes, неизменный desktop entry, реальный exec immutable
path; copy/activation/disk-space/permissions failures; запуск во время копирования;
corruption/extra files/path escape/symlink, downgrade/schema mismatch,
concurrent install и custom profile. Ruff/format/diff и variants guard passed.
Prepare/metadata/helpers/Qt resources/isolated smoke обоих клиентов прошли;
эти smoke выполнялись до завершающих stdlib-only изменений installer helper,
runtime содержимое при этом не менялось. Source build/cache удалены.

Это НЕ завершение T30a: миграции блокируются; backup перед ними, health check/
откат после запуска, autostart перенаправление, реальная новая standalone
N→N+1/чистая ОС/Windows ещё впереди (T30a3). SIGKILL/power-cut не тестировались;
исключения и транзакционные ошибки проверены. Проверка SHA не подпись издателя.
Старые сборки без schemas надо пересобрать. Для installer нужен Python3.9+,
для запуска установленного приложения Python не нужен; системная совместимость
ещё проверяется в T30.
Реальные пользовательские каталоги/ярлыки/аккаунты не менялись. .gitignore
пользователя и темы не входят в commit. Checkpoint:
«feat: install verified Linux bundles with atomic version switching».
Следующее действие — T30/T30a3: актуальный binary, миграционный backup/recovery,
устойчивый автозапуск и полноценная приёмка обновления; затем R02/R03/R04/T31.

# Выпуск — T30a1 завершён, полноценная установка впереди

30 ноября: scripts/install_launcher.py регистрирует пользовательский ярлык
Linux для выбранной готовой папки, иконку и desktop ID org.projectritm.Ritm.
Повторная регистрация меняет цель, удаление сохраняет программу/профиль.
Есть защита чужих файлов и откат записей при ошибке; права root не нужны.
Это НЕ копирование программы/установщик пакетов и НЕ автоматическое обновление.
Для регистрации нужен python3; готовый бинарник запускается независимо от него.
Папку программы сначала разместить в постоянном месте. Команды в packaging/README.

Helper сохраняется во frozen build-info и попадает в новый bundle; build проверяет
его доставку. Он — единственный разрешённый Python helper в output, исходники
самого приложения туда по-прежнему запрещены. app.py задаёт desktop ID/иконку,
включая прямой fallback в XDG icons при пустой теме. Общие изменения перенесены
в root и ОБА клиента, новые helper scripts также в обоих source folders.

Пользователь подтвердил намеренное удаление JPG из полной версии. Убраны
full/root build allowlist и full/root wheel mapping assets/pets; автономный
комплект сохраняет JPEG. pet_asset умеет брать статичный PNG animation pack,
если JPG отсутствует. Guard учитывает это разрешённое различие, остальные
общие параметры pyproject сравниваются. Ничего удалённого не восстанавливалось.
Пользовательские изменения .gitignore НЕ входят в этот commit.

40 package/launcher/guard tests passed (3,46 с), 19 full UI/companion (42,04 с),
17 offline UI/companion (40,64 с); validator/actual icon identity smoke passed.
Full wheel без JPG/со всеми PNG packs; prepare+Qt/assets/isolated smoke обоих
клиентов passed. Детали и порядок проверок TESTING T30a1. Ресурсы/исходники
проверены; native pin/чистый Linux/Windows/новый Nuitka binary не заявлены.
В source folders нет build/cache; helper есть в обоих. T30a in_progress.
Checkpoint: «feat: add Linux menu launcher to desktop releases».
Следующее действие: T30/T30a2 — настоящая установка/замена программы,
проверка актуального standalone и N→N+1 с backup/блокировкой/ошибками/откатом.
Готовность стабильного выпуска этим шагом не объявляется.

# Три комплекта и общие исправления — T30v

30 ноября: пользователь уточнил, что правки не ограничиваются Ritm-desktop.
Общие изменения делать в корневых исходниках и ОБОИХ desktop-папках;
sync-only — в корне/Ritm-desktop-server, сервер — в Ritm-server. Это отменяет
предыдущее правило «править только автономную копию». PROJECT_LAYOUT.md
описывает исключения storage adapters и правила проверки каждого варианта.

Ritm-desktop-server создан из полного runtime allowlist (514 входных файлов),
без tests/docs/профилей/серверов/готовых build. Техническое окружение взято из
проверенного автономного комплекта (явный packaging, lock без dev tools).
Ritm-desktop не менялся. Ritm-server содержит README/.gitignore, реализации
backend пока нет; будущие исходники исключены из общего публичного Git,
планируется отдельный закрытый репозиторий. Никакие рабочие данные не копировались.

Добавлен scripts/check_desktop_variants.py: проверяет root↔full и shared
full↔offline, отличия 4 storage adapters разрешены явно. 2 tests passed (0,44 с),
Ruff/format/diff passed. Full prepare: 551 файл; Qt 359 images/98 sprites/
3 animations и isolated smoke passed. Временные build/cache удалены из комплекта.
Реальный binary/сервер/Windows/native UI этим шагом не проверялись.
Checkpoint: «build: organize offline full desktop and server workspaces».
Следующее действие: продолжить T30/T30a (установка/ярлык/обновление),
общие изменения распространять в оба desktop и root; guard перед сохранением.

# Автономный релизный проект — T30s завершён

30 ноября: по прямому запросу пользователя Ritm-desktop теперь основной
комплект исходников для автономной сборки/релиза, не временная выгрузка.
499 файлов / 42 483 685 байт. Из него удалены tests/docs/GLOSSARY/старый export
manifest, диагностические скрипты и Dockerfile.smoke; оставлены 3 build scripts,
код, QML, manifest-only графика, pyproject/lock/spec и краткие инструкции.
Общие исходники вне Ritm-desktop не менялись; новые runtime-правки выполнять
в Ritm-desktop, НЕ перезаписывать его из старой серверной ветки.

Удалены все sync_*/_sync_wire модули, Sync mixins, capture hooks задач/категорий/
календаря/повторов и объединение/очереди/аккаунты. Рабочие локальные повторы,
сад/награды, календарь и backup сохранены. database_compat.py — только прежний
SQLite DDL/миграция структуры/очистка копий; v25 и старые таблицы сохраняются
для совместимости, без протокола, транспорта, регистрации или обработки очередей.
Локальное чтение названий архивных блоков перенесено в calendar_archive.py.
GitHub Releases/ChatGPT/Copilot/Ollama/Gmail остаются desktop-подключениями.

uv.lock обновлён: удалены dev pytest/ruff и их отдельные зависимости,
packaging добавлен явно в build group. uv lock --check --offline passed (33 packages).
Offline resolve сначала не смог использовать недостающие cached metadata;
обычный разрешённый uv lock завершился, runtime версии не менялись.
Внешние проверки /tmp/ritm-desktop-checks (НЕ внутри исходного комплекта):
46 core passed/4 server cases deselected (59,51 с); 124 regression passed,
1 case --capture закономерно failed на удалённом sync module (223,00 с).
Отдельный offline task UI: 15 passed/1 capture deselected (19,86 с).
Начальные GUI failures после отделения исправлены переносом local title reader.
Старый профиль v25 → автономный TaskStore → backup/restore passed, cloud APIs absent.
Ruff/format 92 Python passed; internal import graph missing=0.
Wheel 490 entries: каждый выбранный package input побайтно сверён,
Qt 359 изображений/98 garden sprites/3 animations passed.
Prepare (524 files), isolated source smoke и deploy dry-run passed.
После проверок build/cache удалены из Ritm-desktop; extra/missing=0.

Подробности — DESKTOP_SOURCE_AUDIT.md. Полная повторная Nuitka-компиляция,
чистый Linux, Windows, native UI, T30a и аудит безопасности пока не выполнены.
Исходники автономного проекта теперь сохраняются в локальном Git основного
workspace; внутренний .git/история в Ritm-desktop не копируются. Commit:
«refactor: isolate desktop release source without cloud synchronization».
Следующее действие: T30/T30a — собрать из Ritm-desktop, проверить standalone,
добавить установку/ярлык и безопасную замену версии с сохранением профиля.

# Стабильный desktop — T12b завершён

30 ноября: начата подготовка стабильной автономной версии по согласованному
порядку. В редакторе самостоятельного события есть «Удалить событие» и
отдельное подтверждение. Отмена сохраняет запись; успех закрывает окна и
обновляет календарь. Ошибка сохраняет форму и событие. Worker проверяет
исходные title/start/end, store атомарно проверяет expected и запрещает
удаление рабочего блока задачи; удаление и local capture в одной транзакции.
Схема базы/зависимости не менялись. Ночное событие удаляется как одна запись.

Изменены application/calendar.py, storage/sqlite.py, ui/tasks.py,
qml/CalendarPane.qml, test_calendar_events.py, ui_event_scenario.py и docs.
Шесть source/test файлов также перенесены в Ritm-desktop после сверки прежних
хешей; EXPORT-MANIFEST обновлён. Остальная копия и темы не менялись.
9 event tests passed (14,42 с), 72 regression passed (26,71 с), Ruff/format,
qmllint/diff passed; детали TESTING T12b. Linux offscreen/temporary profiles;
Windows/native/готовый бинарник/полный набор не перепроверены. Настоящие
аккаунты/сеть/профиль не использовались. Полный стабильный выпуск не заявлен.
Checkpoint: локальный commit «feat: delete calendar events with confirmation».
Следующее действие: T30/T30a — проверить актуальный standalone и оформить
установку/ярлык/обновление с сохранением профиля; затем R02/R03/R04/T31.
T41/T42 не включать в обязательный offline-выпуск.

# План удаления событий календаря — T12b

30 ноября 2026: по запросу пользователя добавлена T12b (todo, после T12a).
Кнопка «Удалить событие» в редакторе, подтверждение/отмена, удаление только
выбранного самостоятельного события, обновление всех частей ночного события,
сохранение после перезапуска и обработка ошибок. Критерии проверок — TASKS.
SPEC S05 дополнен согласованным поведением. Код и desktop-копия не менялись,
реализация и тесты не запускались: это только план. diff --check passed.
Checkpoint: «docs: plan confirmed calendar event deletion».
Следующее действие по этой правке — реализовать T12b при переходе к ней;
текущим запросом выполнение не поручено. Остальной порядок этапов сохранён.

# Уточнение desktop-экспорта

По замечанию пользователя из Ritm-desktop удалены общая история/планы проекта,
документация серверной синхронизации и её тесты/фикстуры (123 файла).
Вместо полного docs оставлены две короткие инструкции desktop:
DEVELOPMENT.md и TESTING.md; README уточнён, EXPORT-MANIFEST пересчитан.
В копии 661 файл. 34 packaging tests passed (3,24 с), 966 desktop tests
collected без ошибок (3,77 с); весь набор не запускался повторно.
Runtime source/миграции не менялись: существующие внутренние зависимости
от клиентских sync-заготовок остаются, полное отделение НЕ заявлено.
В scripts нет серверных sync-скриптов: только сборка и desktop probes/checks.
Исходный проект сохранён. Checkpoint: «docs: narrow desktop export documentation».
Следующее действие: отдельная переработка потребуется, если нужно удалить
и внутренние sync-модули; не вырезать миграции механически из готовой копии.

# Экспорт desktop-исходников — T30pub

По запросу пользователя создана отдельная папка Ritm-desktop/ внутри проекта:
782 файла, около 47 МБ. Только runtime allowlist + manifest-referenced assets,
tracked desktop scripts/packaging/tests/docs, pyproject/uv.lock/spec/Python version.
Новый README описывает запуск/сборку; .gitattributes фиксирует LF для текста.
EXPORT-MANIFEST.json фиксирует SHA-256/размер и исходный commit.
Без .git/history, .venv, серверов, профилей, баз, секретных файлов, build/dist,
генераторов графики/неиспользуемых макетов. Исходная папка проекта сохранена.

Из копии реально подготовлен compile snapshot (551 файл), Qt/isolated smoke
passed; 34 packaging tests passed (5,07 с). После проверок build и bytecode
удалены; финальные 782 пути и SHA-256 сверены с manifest, forbidden paths 0.
Настоящая повторная компиляция не запускалась. Пользователь сообщил, что
предыдущая сборка работает и основные функции проверены; это не чистая ОС/T30a.
Лицензия не выбрана, автоматическое добавление LICENSE не выполнялось.
Публикация и создание удалённого репозитория не выполнялись.
Экспорт игнорируется исходным Git, чтобы не закоммитить дубликаты; отдельный
.git в копии не создавался. Изменения исходных runtime-файлов отсутствуют.
Checkpoint: локальный commit «docs: record desktop source export».
Следующее действие: пользователь может открыть Ritm-desktop как отдельный
проект и загрузить содержимое в отдельный GitHub-репозиторий; лицензию выбрать
отдельно. T30/T30a/T31 остаются со своими непроверенными критериями.

# Исправление остановки компиляции — T30p1

29 ноября 2026: пользователь запустил настоящую сборку; Nuitka остановился
на metadata pycparser без включённого пакета. Это ошибка подготовки T30p,
не проблема пользовательских данных. Минимальный настоящий Nuitka repro
подтверждает тот же FATAL (/tmp/ritm-metadata-red.log); regression test
на реально подготовленном spec сначала failed, затем прошёл.

release_inputs.py теперь явно запрашивает metadata только github-copilot-sdk,
чью версию проверяет приложение; пакет copilot включён явно. Полный dependency
inventory/versions/licenses остаётся в inputs, принудительное включение всех
транзитивных metadata удалено. 34 tests passed (2,94 с), Ruff/format passed.
Новый набор: build/prepared/ritm-0.1.0-linux-x86_64-2afba679aa2d.
Подготовка, isolated smoke и deploy dry-run прошли. Настоящий Nuitka
с copilot+SDK metadata завершил --generate-c-only (exit 0),
/tmp/ritm-metadata-green.log. Полная сборка ещё не завершена,
T30/T30a/T31 не закрыты. Прежние immutable inputs не переписываются.
Следующее действие: повторить `.venv/bin/python scripts/build_linux.py`
без --prepared со старым набором. checkpoint: «fix: avoid unused distribution metadata in Nuitka».
Параллельные исходники/графика компаньонов не изменялись и не коммитятся.

# Текущее состояние — подготовка конечной компиляции T30p

29 ноября 2026: подготовлены входные данные Linux desktop, без запуска Nuitka.
Готовый набор: build/prepared/ritm-0.1.0-linux-x86_64-3780ba214b85 (551 файл).
Явный allowlist кода/34 QML/изображений; manifest-only сад/три PNG-компаньона,
Copilot CLI 0.1.32, metadata/tzdata/SecretService/Qt Network и доступные notices.
inputs.json фиксирует SHA-256, размеры, права, Python/зависимости/tools/Git dirty.
Набор включает текущие незакоммиченные T29a–T29c по содержимому; их исходники
и графика не входят в commit подготовки и не изменялись этим шагом.

33 packaging tests passed (0,47 с), Ruff passed. Изолированный запуск из набора,
декодирование Qt всех 359 изображений/98 garden sprites/трёх animation manifests
и pyside6-deploy dry-run прошли. В smoke остаются предупреждения необязательных
QML Connections; exit 0, входные файлы не изменены. GCC/readelf/patchelf,
Python.h, qmlimportscanner доступны; Python 3.12.3, glibc 2.39.
Это НЕ проверка переносимости на более старый Linux.

T30 in_progress; T30p done. Реальная компиляция/чистый Linux/T30a/T31/Windows
не выполнены. Лицензия приложения и отсутствующие тексты third-party licenses
требуют отдельного решения перед публикацией; ничего не опубликовано.
Изменены scripts/build_linux.py, release_inputs.py, check_prepared.py,
packaging/README.md, desktop-inputs.json, pysidedeploy.spec, release tests и docs.
Checkpoint: локальный commit «build: freeze verified desktop compilation inputs».
Точное следующее действие:
`.venv/bin/python scripts/build_linux.py --prepared build/prepared/ritm-0.1.0-linux-x86_64-3780ba214b85`
После компиляции проверить итоговый standalone на чистом Linux, затем T30a/T31.
Инструкция и ограничения: packaging/README.md. Старый dist не перезаписывается.

# Текущее состояние — готовность desktop перед T31

29 ноября 2026: запрос проверить самостоятельную версию без собственного сервера.
Вердикт: T31 не начинался, поскольку T30/T30a остаются todo. Текущий source/wheel
есть, но dist содержит старый T02 (один application QML/155 строк, без сада и
трёх новых pets); нынешний Main.qml — 3138 строк/34 QML в source. Актуальный
standalone и N→N+1 на чистом Linux не проверены. T41/T42 не блокируют offline
выпуск; Claude/бабочки/API-ключи не возвращались в обязательный объём.

DESKTOP_READINESS.md фиксирует состав/ограничения. Wheel в /tmp: 517 записей,
41 288 029 байт, все QML и runtime pets/garden; forbidden path matches 0.
check_garden_wheel passed: Qt 98 игровых PNG/100 клеток вне checkout.
Ruff src/tests/scripts, qmllint 34 QML и diff passed.
Первый full: 1789 passed/27 failed (992,29 с), /tmp/ritm-desktop-readiness-full.log.
Это не зелёный единый запуск. 20 failures — запрещённые localhost sockets:
разрешённые fake повторы ChatGPT 24 / Ollama 9 / Gmail 1 / media 1 passed.
Остальные 7 — старый test harness/fixture: GUI garden/archive/export/month/
Pomodoro после правок 41 passed (134,68 с), weekly 4 passed (6,08 с).
Все исходные failures покрыты повторами, полный прогон после test-only изменений
не повторялся. Windows/native/manual/security/performance/install не заявлены.

Изменены только шесть test-helper/scenario/fixture файлов и документация;
app source/схемы/PNG/deps не менялись. Прямые backend calls вместо UI не вводились,
production migration не ослаблялась. Полный исходный source fingerprint не изменился
(см. DESKTOP_READINESS). Никаких настоящих аккаунтов/платных запросов/публикации.
Параллельная работа T29a–T29c не включена в этот commit.
Checkpoint: локальный commit «test: verify desktop readiness before release».
Точное следующее действие по desktop-запросу: T30 (актуальная standalone упаковка),
затем T30a (установка поверх прежней с сохранением профиля), затем T31. Серверную
часть не начинать; не объявлять T30/T30a/T31 выполненными по результату wheel.

# Текущее состояние — вертикальный скачок компаньона T29c

29 ноября 2026: выявлен сдвиг в исходных PNG, не изменение размера холста:
у dragon focus_loop 030–034 и второго idle dragon/dog кадр 002 нижняя
непрозрачная строка меняется 443→435→443. Все холсты 512×512, DPR=1.
Компенсация в worker относительно manifest.anchor_px действует только на
idle_1/idle_2/focus_loop при отклонении более 1 px. Исходники PNG не меняются,
переходы/полёт happy и однопиксельные движения сохраняются. frameOffset
применяется одинаково к QML image.y и QRegion, геометрия окна прежняя.

Изменены platform/companion.py, CompanionWindow.qml, test_companion_animation.py,
ui_reactions_scenario.py и SPEC/ARCHITECTURE/TASKS/STATUS/TESTING.
Минимальная регрессия: до компенсации смещённый кадр получил 0 вместо 8 px
(1 failed, 0,26 с); после исправления pure-проверки проходят. GUI напрямую
проверяет worker→player→QML на кадрах 001/030/035: постоянное положение лап
и окна. Первоначально проверка GUI ошибочно выполнялась с reduce_motion=True,
после явного включения анимации повторена. Финальный companion-набор:
32 passed (41,04 с), /tmp/ritm-anchor-final.log; подробности — TESTING T29c.
Ruff check/format трёх Python, qmllint CompanionWindow.qml, diff --check passed.
X11 display :0 недоступен (XOpenDisplay=None), native/Windows/Wayland/manual/
полный pytest не выполнялись. Временные профили, без сети/личных данных.

Изменения пока не закоммичены: .git доступен только для чтения (см. T29a).
Ветка codex/calendar-events, HEAD 13b9809; изменения updater уже закоммичены
отдельно, здесь не редактировались. Следующее действие после проверки: сохранить
T29a–T29c при доступной записи .git; затем основная T41c5f. При сохранении жалобы
проверить native X11 после восстановления доступа к display, прежде чем менять
геометрию окна или оставшиеся исходные движения.

# Текущее состояние — реплики над компаньоном T29b

## Проверка обновлений standalone desktop — T30b1 done

29 ноября 2026. По запросу пользователя источник — публичный GitHub Releases
Slava-silang/Ritm-Decktop. Один async check при обычном старте, окно с открытием
release/«Позже»/skip версии (updates.ini); нет сервера/аккаунта/токена.
Timeout/ограничение ответа/проверка stable числовых версий/TLS/без redirects;
ошибки сети и отсутствие выпуска не мешают работе. --no-update-check и smoke
не обращаются к GitHub. Скачивание/исполнение пакета не добавлены: T30/T30a/
остаток T30b с подписями и платформенной установкой остаются открытыми.

Изменены app.py/Main.qml; новые ui/updates.py, test_updates.py,
ui_updates_scenario.py, UPDATES.md и записи в docs. Qt dependencies/БД/версия
0.1.0 не менялись. 33 passed (35,65 с), /tmp/ritm-updates-acceptance.log:
fake network, QML update dialog, task UI/start/exit regression. Ruff check/format
4 Python, qmllint Main.qml и diff passed. Windows/native/manual/реальная установка
не проверены; релизы/ключи/сервер не публиковались. Read-only GitHub connector
подтвердил публичный release repo; реальные tests без сети и личных данных.
Параллельные изменения PNG-компаньонов сохранены, в этот commit не включены.
Checkpoint: локальный commit «feat: check desktop updates from GitHub Releases».
Далее основной план T41c5f; упаковка/установка — T30/T30a/T30b отдельно.


29 ноября 2026: по явному запросу пользователя убрана тестовая нижняя плашка
и название состояния. Реплики появляются только во время сообщения в облачке
над PNG, с указателем на персонажа. Верхние 100 px зарезервированы постоянно:
появление текста не двигает персонажа/окно. Без текста верх исключён из маски;
маска обновляется при изменении/истечении/отключении реплики даже в reduce_motion.
Частота/время/содержание сообщений и настройки не менялись.

Изменены CompanionWindow.qml, platform/companion.py, ui_companion_scenario.py,
ui_reactions_scenario.py и SPEC/TASKS/STATUS/TESTING. GUI проверяет видимость,
положение и точный текст облачка, удаление его области из маски после истечения;
координаты drag приведены к новому положению PNG. Снимок pet-happy.png
из /tmp/pytest-of-slava/pytest-49/test_reactions_gui_and_fullscr0 осмотрен.
Ruff check/format трёх Python, qmllint CompanionWindow.qml, diff --check passed.
Targeted pytest: 31 passed (40,55 с), /tmp/ritm-speech-tests.log;
подробности — T29b TESTING.md. Native X11/Windows/Wayland/
ручная проверка системных кликов/полный pytest не выполнялись.

Изменения не закоммичены: .git в текущей среде только для чтения (см. T29a).
В дереве присутствуют также незавершённые изменения app.py/Main.qml/updates
другой работы; они не редактировались и не включались в этот шаг.
Следующее действие: зафиксировать отдельно T29a/T29b при доступной записи .git,
затем продолжить основную T41c5f с учётом параллельных изменений обновлений.

# Текущее состояние — PNG-компаньоны T29a

29 ноября 2026: по запросу пользователя подключены предоставленные наборы
ritm-red-dragon/ritm-kitten/ritm-jack-russell. Pure Animation читает тайминги,
два ожидания/переходы, focus_start/loop/end и happy; пауза и reduce_motion
используют static_frames. Happy сохраняет существующие 8 секунд реакции.
Worker загружает кадры; frameImage/20-мс timer и маска текущего PNG не создают
busy/записей. Перетаскивание не сбрасывается сменой кадра. PNG nearest-neighbor,
при скрытии кадры не продвигаются. Старые JPG/настройки/БД сохранены.

Изменены platform/storage companion, QML CompanionWindow, pyproject, два GUI
сценария, docs; новые domain/companion_animation.py, test_companion_animation.py
и runtime manifest/frames трёх наборов (250 файлов). Остальные пользовательские
assets/theme_*, иконка, generated_images и preview-материалы не изменены.
Финальный companion-набор: 31 passed (40,52 с), /tmp/ritm-animation-focused.log.
Проверки/ограничения — новая запись T29a в TESTING.md. Wheel собран локальным
cached hatchling после DNS-отказа обычного uv build; все 250 runtime-файлов
побайтно проверены, Qt загрузил все кадры вне репозитория. Осмотрен offscreen
снимок pet-happy.png. Ruff/format, qmllint, diff --check passed.
Расширенный набор: 44 passed/1 failed (47,23 с); сбой ширины pomodoroPane
воспроизводится на исходных platform/storage/QML компаньона из HEAD (5,01 с).
Linux offscreen автоматизация не заменяет ручную проверку native X11-кликов;
native/Windows/Wayland/standalone и полный pytest не проверялись.

Изменения НЕ закоммичены: git add отклонён файловой системой — .git доступен
только для чтения (index.lock). Исходная ветка codex/calendar-events,
HEAD b804faa. Личные профили/сеть ИИ/аккаунты не использовались.
Точное следующее действие: при доступной записи .git зафиксировать T29a вместе
с runtime manifest/frames; затем продолжить основной T41c5f по прежнему плану.

# Текущее состояние

## Третий блок T41c5e завершён

29 ноября 2026. Реализованы incoming ordinary/regular/history lifecycle,
calendar/category archive и orphan captions, local retention/trash/files,
version/capture proof, completion dedupe и новые remote garden awards один раз.
InitialMergeService создаёт backup и привязанный к профилю/очереди/snapshot
предпросмотр; local/remote choices не обходят pending/UUID/epoch guards.
Структурный initial remote choice сохраняет удаляемые местные ветки/файлы в trash.
Контракт: SYNC_BLOCK3_ACCEPTANCE.md. Tasks v25, Garden v7, deps прежние.

46 новых lifecycle сценариев; focused source/store/trash/outbox/prepare 125 passed
(15,20 с), /tmp/ritm-third-provenance-final.log. Final expanded 1122 passed/11 deselected
(110,84 с), /tmp/ritm-third-final-verified.log. GUI Linux offscreen 5 passed (39,21 с),
/tmp/ritm-third-gui-final.log. Ruff check/format 19 Python, qmllint двух
изменённых QML и diff --check passed. Native X11 попытка 3 failed (2,97 с):
нет соединения с display :0, /tmp/ritm-third-native.log; успешной native
проверки нет. Windows/manual/full app pytest не выполнялись. Сеть/аккаунты/
платные запросы/личный профиль не использованы, только temporary fake profiles.

Новые файлы: storage/sync_lifecycle.py и sync_merge.py,
application/sync_merge.py, tests/test_sync_inbound_lifecycle.py и acceptance doc.
Изменены inbound pure/storage, sqlite/schema/backup/capture/outbox/source,
garden_events, calendar UI/QML, historical test fixtures и docs.
Backup сохраняет completion_claims/orphan captions, очищает sync version/clock/
capture evidence только в копии; v24 migration сеет старые claims. Старые
frozen requests не меняются. Auth plan и пользовательские assets/theme_*,
Mint Rhythm Wave and Sprout.png, generated_images не затронуты.
Checkpoint: локальный commit «feat: complete desktop sync inbound merge block»
(этот статус включён в него).

Точное следующее действие после фиксации: T41c5f — четвёртый блок worker/runtime/
UI с подменным transport, InitialMergeService/dirty editor protection/общим
поясом и offline/retry/cancel. Затем T41c5g — два fake клиента и end-to-end
приёмка T41c. Реальный сервер/регистрация/сеть не начинать до завершения T41c.
Исторические incomplete/unsupported checkpoints ниже заменены acceptance v25.

# Текущее состояние

## Локальный календарный архив: основание для incoming deletes

29 ноября, T41c5e in_progress. Tasks schema v24, Garden v7, зависимости прежние.
CalendarArchiveMixin хранит отдельную отметку root/block, исходные интервалы
сохраняются. Local root delete/restore атомарно скрывает/возвращает только
свои блоки; самостоятельный архив не возвращается вместе с задачей. Backup
сохраняет видимость/причину/дату, strips remote stamps только в копии. v23
migration/backup поддержаны. Guarded incoming restore обновляет физическую
строку вместо duplicate INSERT. SYNC_CALENDAR_ARCHIVE.md.

Проверки: focused 80 passed/1 deselected (11,78 с),
/tmp/ritm-calendar-archive-focused-final.log. Linux offscreen calendar/backup
GUI 2 passed (16,30 с), /tmp/ritm-calendar-archive-gui.log.
Expanded 1076 passed/11 deselected (103,68 с),
/tmp/ritm-calendar-archive-expanded.log.
Ruff check/format 10 Python и git diff --check passed.
Windows/native/manual/full app suite не проверены. Только temporary profiles,
без сети/аккаунтов/личного профиля. Auth plan не менялся.

Изменены storage/calendar_archive, sqlite/backup/sync capture/inbound/sanitizer,
migration fixtures, новые tests/test_calendar_archive и два sync test файла;
ARCHITECTURE/DEVELOPMENT/TESTING/TASKS и этот статус. Пользовательские assets и
generated_images не тронуты. Checkpoint: локальный commit «feat: persist local calendar archive visibility»
(этот статус включён в него).

Точное следующее действие: подключить incoming block user_deleted resolver
к архиву с причинностью root/block, bootstrap protection скрытых записей,
проверками epoch/rollback/replay. Приём отдельных incoming deletions пока
по-прежнему guarded; этот шаг — хранение, а не завершённый calendar merge.
Затем regular/history/orphan captions/completion ledger/capture-base proof и
initial conflict choices. Третий блок НЕ завершён; runtime/сервер не начинать.

# Текущее состояние

## Входящие удаления ordinary задач и веток

29 ноября, T41c5e in_progress. ArchiveNode owner выделен в transaction-private
_archive_node, общий для manual и incoming. Root deletion/prune архивируют
локальные before/after snapshots, не удаляют файлы/focus/identity/history.
Restore_event промежуточных writes не выдаёт phantom completion garden awards.
Barrier берётся из applied snapshot и verified own effects; nodes из markers/
trash не возвращаются без нового epoch. Linked calendar хранится физически,
remote root restore ждёт определённого block состояния. Pending protection,
atomic rollback и no echo сохранены. SYNC_INCOMING_TRASH.md.

Проверки: focused 60 passed/2 deselected (7,15 с),
/tmp/ritm-incoming-trash-final-proof.log; expanded 1071 passed/11 deselected (98,22 с),
/tmp/ritm-incoming-trash-verified.log.
GUI offscreen 3 passed (22,21 с), native X11 2 passed (15,05 с).
Ruff check/format 6 Python и diff passed. Schema v23/garden v7/deps прежние;
Windows/manual/full app suite не выполнялись. Только temporary fake profiles,
без аккаунтов/сети/личных файлов. Старые v6/v7/v8 test fixtures исправлены без
изменения production migration. Auth plan из commit f74e61e сохранён.

Изменены sqlite/sync_inbound, новые test_sync_incoming_trash, inbound/attachment/
cleanup tests и docs. Следующее T41c5e: incoming regular/history lifecycle,
calendar archive/orphan captions, completion dedupe/rewards, capture-base proof
после входящего epoch и initial conflict choices. Третий блок НЕ завершён;
runtime/сервер не начинать. Пользовательские assets/theme_* не тронуты.
Checkpoint: HEAD, «feat: preserve local trash for incoming task deletions».

# Изменение плана: внутренняя регистрация Ритма

28 ноября 2026: по запросу пользователя Telegram-auth заменён собственной
регистрацией. T41a4 done (только план); T41d1–d4/T41e/T42/T41p todo.
Desktop генерирует логин/пароль/отдельный recovery secret, сервер создаёт owner;
Mini App входит по данным Ритма, Telegram ID/initData не являются авторизацией.
Смена/recovery отзывают все сессии; recovery одноразовый. AUTH_PLAN.md содержит
путь пользователя, границы хранения, API/retry/лимиты, AUTH01–AUTH12 и правовую
подготовку до реальных данных. Прежние записи о Telegram-входе ниже — история,
заменены этим решением. Бонус будущей регистрации 200 монет сохранён для Ритма.

Изменены AUTH_PLAN/SYNC_PROTOCOL/SPEC/TASKS/ARCHITECTURE/RELEASE_CHECKS/
GARDEN_ECONOMY/GARDEN_ACHIEVEMENTS/TESTING/STATUS. Код/профиль/схемы/зависимости
не менялись; сервер/бот/аккаунты не создавались, личные данные не отправлялись.
Проверки: git diff --check — passed; уникальность task ID, шесть новых
ID, 12 критериев AUTH и локальные Markdown-ссылки — passed. Автотесты приложения, GUI/Linux/Windows и юридический аудит не
выполнялись. Пользовательские assets/theme_* не затронуты.

Точное следующее действие основной разработки: продолжить T41c5e, третий блок
incoming lifecycle/retention/regular/history/completion ledger и initial merge.
Затем runtime/UI; серверные T41d1–d4 — после локального T41c. T41p блокирует
реальные данные/публичный запуск, но не синтетическую разработку. Без E2EE и
без серверных backup — прежние решения, их правовую/техническую применимость
проверить T41p; формальное соответствие закону не заявляется.
Локальная фиксация: изменения пока не закоммичены.

# Текущее состояние

## Третий блок: первый атомарный incoming write path

Tasks schema v23: sync_applied_snapshot отделён от received/outgoing cache;
миграция не переносит cache в applied и не включает применение автоматически.
Новый storage/sync_inbound.py: coherent canonical/pending/trash-file-owner read,
preview BEGIN / apply recompute BEGIN IMMEDIATE, inverse mapping и verified own
ack proof. Поддержаны clean bootstrap и ordinary non-destructive writes,
category/block updates, retention и точные completed_at старого bootstrap.
Входящие writes без echo; old bootstrap garden mirror обновляется без наград.
Pending/dirty-input/destructive/regular/new completion/orphan caption gates
оставляют целый batch без частичного применения. SYNC_INBOUND_STORE.md.

Проверки: focused 71 passed (5,93 с), /tmp/ritm-inbound-store-final-focused.log;
expanded 1049 passed/9 GUI deselected (98,34 с), /tmp/ritm-inbound-store-expanded.log.
GUI Linux offscreen backup+recurrence 3 passed (24,87 с),
/tmp/ritm-inbound-store-gui.log; Ruff check/format 9 Python и diff passed.
Временные профили/fake replies, без сети/личного профиля. Garden v7/deps прежние.
Windows/native/manual/full app suite не проверены.

Изменены pure inbound proof, новый storage mixin, sqlite/backup/sanitizer/schema
fixtures, inbound store tests и docs. Следующее T41c5e: atomic deletion/prune/
regular/history lifecycle с сохранением локальной корзины/файлов, orphan calendar
caption и completion ledger/new remote garden rewards; initial conflict choices
и общая приёмка затем. Третий блок ещё НЕ завершён, runtime/server не начинать.
Checkpoint: HEAD, «feat: apply guarded incoming sync transactions».


## Третий блок начат: безопасное входящее сравнение

Новый integrations/sync_inbound.py: pure three-way preview по canonical local,
incoming и последнему APPLIED snapshot (не outgoing cache), explicit pending
keys. Bootstrap conflicts, retention/absence preserve history, regular close
retire_rule не удаляет physical tree. Node protects root, dependency cascade
category→root→block; local history references сохраняют category. Global UUID
ownership/role transitions и revision/epoch/server checks без записи в профиль.
Контракт/границы — SYNC_INBOUND_PREVIEW.md. Новые tests/test_sync_inbound.py:
30 passed (0,28 с), /tmp/ritm-inbound-preview-final.log; expanded 1025 passed/9 GUI deselected (94,84 с),
/tmp/ritm-inbound-preview-verified.log.
Ruff check/format и diff passed. Schema tasks v22/garden v7/deps прежние.
GUI/native/Windows/manual не выполнялись; UI/личный профиль/сеть не менялись.

Следующее действие T41c5e: coherent TaskStore canonical/pending adapter и durable
applied baseline/cursor, atomic incoming apply без echo с сохранением local-only
history/trash/files; ledger для новых remote completion/garden rewards ровно
один раз, без bootstrap старых наград. Third block ещё НЕ завершён; runtime/
server не начинать. Изменены sync_inbound, test_sync_inbound и docs; Checkpoint: HEAD,
«feat: preview incoming sync without overwriting local work».


## В план добавлены обновления приложения

По запросу пользователя 28 ноября добавлены T30a (обновление пакетом поверх
старой версии) и T30b (встроенная проверка/загрузка/установка после первого
выпуска). Согласованные требования — SPEC S15, критерии RELEASE_CHECKS.md.
T31 зависит от T30a; T32 проверяет соответствующий Windows-путь. Профиль и
очередь сохраняются, перед миграцией — копия, встроенная установка проверяет
подпись. Источник выпусков независим от сервера синхронизации; публикация и
конкретное размещение этим не разрешены. Реализация не начата, T30–T32 не
возобновлены. Следующее действие основного проекта прежнее: T41c5e, третий блок
inbound/merge/retention/garden rewards. Изменены только TASKS/SPEC/RELEASE_CHECKS/
STATUS; проверены ссылки/зависимости и diff, код и тесты не запускались.
Checkpoint: HEAD, «docs: plan application updates without reinstalling».


## Второй блок завершён: категории, календарь и AI capture

Приёмка T41c5d — SYNC_BLOCK2_ACCEPTANCE.md. Calendar side effects в чистом
sync_calendar_effects связывают source delete/skip с той же receipt revision.
Task/regular/occurrence cascade restoration использует persistent lineage и
canonical mapping; более новая foreign deletion остаётся conflict. Skipped
unfinished current не публикует blocks; completed/retained history сохраняет
корректные связи/caption. Receipt+snapshot проверяют обязательные cascade effects
и откатываются вместе при неполном ответе. Все AI owning paths проверены в
полном exchange/restart, update, idempotent replay и receipt failure rollback.

Изменены sync_calendar_effects (новый), sync_block_prepare, sync_outbox,
sync_snapshot, test_sync_prepare_loop, новый test_sync_block2_acceptance и docs.
Schema tasks v22/garden v7/deps прежние. Focused proof 59 passed (19,04 с).
GUI offscreen 6 passed (104,16 с), native X11 3 passed (28,24 с); итоговый
expanded 995 passed/9 GUI deselected (97,67 с), /tmp/ritm-block2-verified.log.
Ruff check/format шести Python и diff passed. GUI до последнего storage receipt guard; его путь
проверяется focused/full. Windows/manual/full application suite не выполнялись.
Временные профили/fake replies, без сети/реальных аккаунтов/личных данных.

Следующее действие — третий из пяти блоков: inbound/initial merge/retention/
local preservation/exactly-once garden remote rewards. Затем runtime/UI/auth
и два клиента. Реальный transport/server/Mini App не начинать. Пользовательские
assets/theme_* не тронуты. Checkpoint: HEAD,
«feat: complete category calendar and AI sync capture block».


## Второй блок: календарь подключён к подготовке очереди

SyncBlockPrepareMixin готовит immutable block intents после подтверждённых task/
regular projections, использует known cached bases и local→wire parent mapping.
Coalescing unpublished edits, receipt-covered prefix retirement, restart/pending
new edits и atomic rollback. Retention 30 суток/точная граница, archived caption
только при подтверждённом retention root. Unknown parent и foreign user_deleted
не возвращаются молча. Ordinary root-delete cascade требует точный own receipt.
Контракт/ограничения: SYNC_BLOCK_PREPARE.md. Schema v22/garden v7/deps прежние.

Изменены sync_block_prepare (новый), sync_prepare_loop, sync_outbox, новые
 test_sync_block_prepare и обновлён test_sync_block_capture. Focused 45 passed
(6,93 с), /tmp/ritm-block-prepare-proof-focused.log. Expanded 938 passed/6 GUI deselected (81,93 с),
/tmp/ritm-block-prepare-verified.log; Ruff check/format и diff passed.
GUI/native/Windows/manual не выполнялись, UI не менялся. Только disposable
профили и fake snapshot/receipts, без реального сервера/аккаунтов/сети.

Следующее действие: regular/history cascade и skipped/retained parent acceptance,
полный AI writer roundtrip audit, затем приёмка всего второго блока. Второй блок
ещё НЕ завершён. Inbound/runtime/server не начинать. Checkpoint: HEAD, «feat: prepare durable calendar sync operations».


## M02 — слияние новой темы «Джунгли»

Конфликты codex/design-refresh объединены с текущей desktop sync schema v22.
Сохранены dusk, независимый panel left/top, подробный GardenProgress и все
новые sync files. Новые jungle assets/анимации/DialogVisitor приняты. DR12–DR18
обозначают задачи дизайна из другой ветки; прежние D05–D08 не перезаписаны.
Проверки: appearance+dusk+recurrence 34 passed/1 failed (устаревший menu count),
затем dusk 2 passed (33,84 с). Garden progress/runtime/planning/block journal
59 passed/1 failed (legacy expected без panel), затем legacy 1 passed (7,57 с).
Все 95 целевых случаев пройдены по совокупности. QML lint всех компонентов,
Ruff check/format и diff passed. Linux offscreen; native/Windows/manual не
проверены. Логи /tmp/ritm-jungle-*.log. Merge checkpoint: HEAD,
«Merge jungle theme preserving desktop features». Следующий шаг
основной работы прежний: block journal resolver, не сервер.


Обновлено: 28 ноября 2026 года.

## D18 — папоротник в углу «Джунглей»

Мокрый папоротник встроен в нижний левый угол боковой панели. Стебли обрезаны границами окна. Высота зависит от свободного места ниже навигации. Коммит — `feat: add wet fern to the jungle sidebar`. Проверки — TESTING D18.

## D17 — скольжение капель в «Джунглях»

Листья убраны с диалогов и календаря. Капля исчезает примерно через 1,35 секунды от появления, время до начала скольжения около 0,24 секунды. Коммит — `fix: remove jungle leaves and slow rain drops`. Проверки — TESTING D17.

## D16 — листья и скользящие капли

JungleRain.qml анимирует каплю поверх всего окна, включая диалоги. Листья в RitmDialog.qml и CalendarPane.qml обрамляют углы, черешок календарного листа уходит под нижнюю кромку. Проверки — в TESTING D16. Локальная фиксация — `feat: add rain drops and jungle leaves`.

## D15 — края панелей в «Джунглях»

Лианы и папоротник убраны из боковой панели, карточки задачи и диалогов. В Main.qml и RitmDialog.qml удалена загрузка декора, в qml/jungle удалены два изображения. Проверки описаны в TESTING D15. Локальная фиксация — `fix: remove jungle panel foliage`.

## D14 — лягушка и растения в «Джунглях»

В JungleCanopy.qml лист соединён с кроной стеблем, язык лягушки изгибается и плавно втягивается, а насекомые держатся левее её силуэта. Main.qml и RitmDialog.qml размещают лианы и увеличенный папоротник за краями панелей. Проверки и снимки описаны в TESTING D14. Локальная фиксация — `fix: refine jungle wildlife and foliage`.

## D13 — просмотр «Джунглей»

Меню «Вид» и сохранение настроек разрешают выбрать «Джунгли» до получения достижения за 15 главных задач. Обновлены Main.qml, GardenPane.qml, ui/tasks.py и сценарий сада. Проверки описаны в TESTING D13. Локальная фиксация — `feat: allow previewing the jungle theme`.

## D12 — «Лес после ливня»

Палитра «Джунглей» использует общую раскладку из Appearance.qml и Main.qml. JungleCanopy.qml и изображения в qml/jungle добавляют лес, лягушку на мокром листе, стрекозу и бабочку. JungleWood.qml оформляет главные кнопки. DialogVisitor.qml и RitmDialog.qml отвечают за реакцию мультяшной обезьянки в диалогах. Папоротник и лиана размещены у свободных краёв.

Результаты — в TESTING D12. Локальная фиксация — `feat: add the rainforest jungle theme`. Следующее действие — пользовательский осмотр темы «Джунгли» после её открытия в саду.

## Второй блок: постоянный журнал календаря

28 ноября 2026: schema tasks v22/garden v7. SyncBlockCaptureMixin сохраняет
before/after и зависимости intent/regular в owning transaction. Manual/AI
schedule/mail events проходят общий writer. Logical root archive/restore
фиксирует delete/restore связанных blocks; локальная корзина сохраняется.
No-op/suppression/default off; SQL failure откатывает parent mutation/receipt.
Regular retirement не удаляет facts, на которые ссылается pending calendar.
Backup migration/validator/sanitizer поддерживают новую таблицу и старую v21.
Подробности и границы: SYNC_BLOCK_CAPTURE.md.

Изменены storage sync_block_capture/sqlite/sync_capture/sync_prepare_loop/
backup/sync_intents, migration_support, новые test_sync_block_capture и документы.
Проверки: focused 13 passed (1,91 с); AI+planning subset 34 passed/2 deselected
(4,21 с, до двух последних focused cases); GUI offscreen 3 passed (23,77 с).
Expanded 911 passed/6 deselected (76,33 с),
/tmp/ritm-block-journal-expanded.log (до четырёх дополнительных focused cases).
Ruff check/format и diff passed. Windows/native/manual не
выполнялись; временные профили, без сети/аккаунтов/личных данных.

Точное следующее действие: block journal resolver → parent identity dependency,
local↔wire mapping, cloud 30-day retention/archived caption, immutable commands/
receipts/restart. Затем общий AI audit и приёмка второго блока. Второй блок ещё
НЕ завершён; server/inbound/runtime не начинать. Пользовательские темы не тронуты.
Checkpoint: HEAD, «feat: persist atomic calendar sync changes».


## Второй блок в работе: категории и owning calendar writer

T41c5d: категории capture атомарны с category/task/regular/proposal записью.
Новый sync_catalog_capture.py: create/put/no-op, known cache vs unknown absence,
category-before-task dependency; Task intents теперь продолжают global FIFO.
Regular journal тоже обеспечивает category до frame и сохраняет after_intent.
Incoming/bootstrap suppression не даёт echo; default capture off.

Все четыре календарных write paths сведены в TaskStore._write_work_block:
ручной create/update, apply_schedule, mail independent event. Поведение/UI не
изменены, parent transaction/receipt validation остаются у вызывающего API.
Это подготовка hook, НЕ готовый calendar capture. AI task paths используют
_write_task и уже проходят category dependency. Аудит: SYNC_CATEGORY_CAPTURE.md.

Проверки актуального состояния: 902 passed/6 GUI deselected (75,81 с),
/tmp/ritm-catalog-capture-final-suite.log; focused category 13 passed (1,20 с).
Calendar/mail/AI writer subset 71 passed/1 deselected (3,85 с). GUI offscreen
3 passed (23,94 с), /tmp/ritm-catalog-capture-gui.log; native X11 3 passed
(23,32 с), /tmp/ritm-catalog-capture-native.log. Ruff check/format 5 Python и diff
passed. Schema v21/garden v7/deps прежние; Windows/manual/full app suite не
выполнялись. Пользовательские темы/личные профили/сеть/сервер не тронуты.

Точное следующее действие: durable block journal/capture на общем writer плюс
logical task archive/restore, parent task/regular dependency/local↔wire UUID,
30-day retention/archived caption и AI batch/mail rollback/restart/backup checks.
Затем аудит и приёмка всего второго блока. Transport/inbound не включать;
server design/implementation не начинать. Первый блок остаётся принятым.
Checkpoint: HEAD, «feat: capture category dependencies and unify calendar writes».


## Первый блок завершён: постоянная очередь задач

27 ноября 2026, ветка codex/calendar-events. Приёмка:
**docs/SYNC_BLOCK1_ACCEPTANCE.md**. Очередь ordinary/current/history/ordinary lineage
полностью проходит подготовку → immutable request → verified receipt/full snapshot
→ typed phase/UUID mapping → settled retirement на временных Linux-профилях.
Перезапуск и новые правки во время pending не теряют выполнение/историю/корзину.

Доделаны root_save/delete/restore после stop/detach, current restore как ordinary,
history source create/restore перед promotion, structural/actual historical
reschedule_offline/promote_offline, completed intermediate slots в chains,
late terminal с absent/history/retained destination. Explicit restore former
history не создаёт fake completed record. Global UUID owner gate, exact cached
bases, own typed-effect ancestry и empty policy marker rules отделяют fresh
known revision от foreign deletion epoch. Последний сохраняется как conflict,
не перепривязывает старое дерево и не очищает facts.

Source coverage regular/history/lineage проверяется совместно. Tasks/files/trash,
completion dates, lineage, immutable bytes/receipts/maps сохраняются; SQL failure
откатывает journal/phase cleanup. Приёмочные сценарии и pure proof tests готовы.
Contracts обновлены без старых «не реализовано» в текущих planner docs.

Проверки: **886 expanded passed / 6 GUI deselected (73,77 с)**,
/tmp/ritm-block1-final-verified.log; **3 дополнительных lifecycle passed (1,15 с)**,
/tmp/ritm-block1-extra-acceptance.log. GUI offscreen **3 passed (24,45 с)**,
/tmp/ritm-block1-gui-ready.log; native X11 **3 passed (23,38 с)**,
/tmp/ritm-block1-native-ready.log. Первый native run дал transient early-click
failure; readiness ожидание исправлено в tests/gui_support.py, production UI
не менялся; isolated probe не воспроизвёл сбой, его точная причина не доказана.
Ruff check/format 19 Python и diff passed. Windows/manual/full app suite не проверены.

Schema v21/garden v7/deps прежние. Пользовательские assets/theme_* не тронуты,
личный профиль/аккаунты/реальный server/HTTP не использовались. Global send barrier
остаётся до полного category/calendar/AI capture. Этот checkpoint НЕ завершает
всю desktop sync и не начинает server design/implementation.

**Точное следующее действие: T41c5d, второй из пяти блоков** — проверить owning
SQLite mutation methods категорий/календаря и AI tools, реализовать atomic capture/
dependencies и fault/restart/backup evidence. Затем inbound/merge/garden rewards,
runtime/UI на fake transport и сквозные два клиента. Не менять порядок блоков.
Локальный checkpoint: HEAD, «feat: complete the first desktop sync queue block».

## Архив предыдущих checkpointов

Ниже сохранены исторические передачи работы. Их «не завершено» относится к
прошлым состояниям; текущая готовность первого блока описана выше.


## Первый крупный блок: автоматическая подготовка и settled retirement

prepare_next_sync строит regular/history contexts из persisted snapshot+ledger,
продолжает FIFO/frozen head без смены bytes/op_id и готовит по одной команде.
Обычные captured intents тоже получают known cached base. Snapshot должен
покрывать maximum revision всех applied receipts. Unknown/conflict/blocked
не превращаются в create/успех. Future canonical slots не получают преждевременную
self mapping: исправлен identity_conflict, найденный сквозным тестом.
Четыре команды put→rollover→history create→history create с reopen после каждого
receipt доходят до settled/idle без ручных planner contexts/fake accept. Также
проверены create regular→reschedule→stop, ordinary create, pending/rejected head,
receipt без свежего snapshot и local_refresh_required.
Оба planner возвращают projected_changes — область ответственности. Только
совместный settled без proposals/blocks с покрытием каждого fact позволяет
atomic DELETE служебного журнала и его phase acks. User tasks/trash/lineage,
UUID mappings и immutable requests/receipts сохраняются. SQL failure откатывает
facts/acks вместе; retry старого receipt не воссоздаёт очищенную фазу.
Stop ack требует provenance и обе known representations/counters. После detach
его ack не покрывает последующие ordinary root edits: они остаются вне coverage.
Expanded DEVELOPMENT: 843 passed/6 GUI deselected (56,32 с),
/tmp/ritm-cached-loop-final-suite.log. До последнего coverage regression focused
9 loop passed (1,92 с); pure/current/history subset 63 passed (8,55 с).
Ruff check/format 7 Python, diff passed. Schema v21/garden v7/deps прежние.
GUI/Windows/full application suite не повторялись; UI/transport не включены.
Пользовательские темы/личные профили/сервер не тронуты. Контракт SYNC_PREPARE_LOOP.md.
Первый блок ещё НЕ завершён. Следующее: ordinary lineage root_save/delete/restore
после stop/detach и оставшиеся compound/type/retention случаи довести через тот же
loop до settled; затем аудит coverage. Остальные четыре блока сохраняют порядок.
Checkpoint: `feat: resume cached sync preparation and retire settled facts`.


## Первый крупный блок: очередь — сохранённый server snapshot

Tasks v21: один full remote snapshot сохраняется отдельно от local nodes/trash/
files/facts. save_sync_receipt_and_snapshot атомарно сохраняет applied receipt,
UUID/phase ledger и полный снимок; ошибка любой части откатывает всё. Snapshot
покрывает watermark квитанции и может быть новее уже изменённого/удалённого
результата операции. Защищены generation, полнота/graph/лимиты, общий watermark,
entity revision/epoch и противоречия одинаковых версий. Reopen восстанавливает
actual base: тест готовит следующий rollover по cached revision без fake accept.
Это источник знаний, НЕ inbound merge. Transport/снятие send barrier не включены.
Миграция v20→21 сохраняет очередь/ledger/facts. Публичный backup очищает cache
только в staged-копии; старые архивы v20 приняты, garden v7/deps прежние.
Проверки: expanded DEVELOPMENT 830 passed/6 deselected (53,98 с),
/tmp/ritm-snapshot-suite.log до последних трёх counter guards. Финальный весь sync:
638 passed (27,38 с), /tmp/ritm-snapshot-final-sync.log; focused snapshot 13 passed
(2,30 с). Automated GUI backup+regular: offscreen 3 passed (21,36 с),
/tmp/ritm-snapshot-gui.log; native X11 3 passed (20,71 с), /tmp/ritm-snapshot-native.log.
Ruff check/format 8 Python и diff passed. Windows/ручной визуальный осмотр/full app
suite не выполнялись. Пользовательские темы, личные профили/аккаунты не тронуты.
Первый блок НЕ завершён. Следующее: построение planner contexts из cached snapshot
и ledger, общий preparation loop и доказуемое retirement фактов обеих проекций.
Затем прежние четыре блока: calendar/category/AI capture, inbound/merge/rewards,
runtime/UI на fake transport, сквозные два клиента. Сервер не начинать.
Контракт SYNC_SNAPSHOT.md. Checkpoint: `feat: persist remote sync snapshots atomically with receipts`.


## Первый крупный блок: очередь — история подключена

enqueue_sync_history использует общий atomic persist/freeze с regular. Три offline
completion сохраняются независимо; подтверждение одного не удаляет соседние facts.
Persisted detach/barrier phases восстанавливаются автоматически. History prune/
restore не повторяются после applied receipt/restart; позднее редактирование
готовит put, прежний restore не отменяет новую remote user_deleted отметку.
Общий persist вынесен из regular-метода, identity ledger ограничен реально
использованными узлами history payload/before. Схема v20/garden v7/deps прежние.
Проверки: 624 sync passed (25,58 с), /tmp/ritm-history-prepared-final.log;
6 новых history-prepared passed (1,96 с), /tmp/ritm-history-prepared-focused2.log.
Ruff check/format 3 Python и diff passed. GUI/Windows/full app suite не повторялись:
UI и SQL schema не менялись. Личные профили/аккаунты/сервер не затронуты.
Первый блок ещё НЕ завершён. Следующее: persistent server baseline/receipt effects
для обеих проекций, затем точное retirement только обработанных фактов и общий
preparation loop. До полного покрытия send barrier остаётся; сеть не включать.
Остальные четыре крупных блока: capture calendar/category/AI, inbound/merge/rewards,
runtime/UI на fake transport, сквозная проверка двух клиентов. Общая desktop
синхронизация не готова. Контракт SYNC_PREPARED.md. Пользовательские темы не тронуты.
Checkpoint: `feat: prepare offline history through durable sync queue`.


## Продолжение цели: durable regular preparation

Tasks schema v20: sync_prepared/identities/phase_acks. Новый enqueue_sync_regular
пересчитывает по locked facts и атомарно сохраняет intent+metadata+frozen BLOB.
Retry возвращает прежние bytes/op_id, pending/rejected overlap блокируется.
Verified applied receipt атомарно сохраняет UUID mappings/фазы; ошибка любой
записи откатывает и receipt. Restart восстанавливает phase/barrier knowledge,
контекст не может поменять подтверждённый UUID. Публичные backup очищают staged
ledger; v19 migration сохраняет frozen queue/facts; old archives v19 приняты.
809 passed/6 deselected (51,04 с), /tmp/ritm-prepared-suite.log до последних
дополнительных проверок. Финал sync: 618 passed (24,13 с),
/tmp/ritm-prepared-final-sync.log; focused 25 passed (3,78 с),
/tmp/ritm-prepared-final-focused.log. Automated GUI offscreen 3 passed
(23,46 с), native X11 3 passed (20,86 с), /tmp/ritm-prepared-gui.log и
/tmp/ritm-prepared-native-retry.log. Первая native попытка не получила доступ
к :0, повтор с доступом к экрану прошёл. Ruff/diff passed. Ручной визуальный
осмотр/Windows/full application suite не выполнялись.
Цель desktop sync НЕ завершена. Все факты остаются, send barrier не снят.
Следующее: durable history enqueue + baseline/receipt effects и доказуемый
multi-projection retirement; затем category/calendar/AI, inbound/merge/rewards
и runtime на подменном транспорте. Сервер/реальные аккаунты не начинать.
Контракт SYNC_PREPARED.md. Пользовательские темы не тронуты.
Checkpoint: `feat: persist regular sync preparation and receipt phases`.

## Продолжение цели: late offline delete

Добавлены forget_task (явно отсутствующий task target, base0/epoch0, только
маленькая отметка без тела) и close_regular (закрыть известное правило, сохранив
completed source как history, unfinished как retention). Late delete planner
сначала согласует старое completion, затем удаляет известный выбранный слот
или создаёт tombstone для доказанно vacant slot, после подтверждения закрывает
правило. Unknown/retention/чужой root не считаются доказательством удаления.
Никакого upload удалённого текста или создания нового повтора.
608 sync tests passed (22,23 с), /tmp/ritm-late-delete-suite.log; итог focused
9 passed (1,67 с) после добавления полного snapshot. Ruff/diff проверены отдельно.
GUI/Windows/full application suite не повторялись. Schemas v19/v7/deps прежние.
Checkpoint: `feat: preserve history when deleting offline regular tasks`.
Цель desktop sync НЕ завершена. Следующий крупный шаг — durable подготовка
proposals→intents с mappings/phase receipts и точным retirement facts, затем
category/calendar/AI capture, inbound/merge/rewards и runtime на подменном
транспорте. Structural/day guards не обходить. Сервер не начинать. Пользовательские
assets/theme_* не тронуты.

## Продолжение цели: late offline stop

Добавлен stop_offline wire/intent/receipt и pure effects из трёх записей:
regular mark, source history/retention, выбранная ordinary task. Source completion
сначала подготавливается отдельным put, затем закрытие без исторического
rollover и без новых незамеченных повторов. Current planner требует явный
terminal vacant base и birth/identity/occupied proofs. Task deadline сохраняется,
общий mapped_task_record не помещает ordinary данные в недопустимый Regular DTO.
599 sync tests passed (20,87 с), /tmp/ritm-offline-stop-final.log.
Transition_change связан с stop fact; финальный повтор 599 passed (20,59 с),
/tmp/ritm-offline-stop-final2.log. Focused
55 passed (4,64 с), /tmp/ritm-offline-stop-focused-final.log. Старый тест missing
terminal target уточнён: сначала допустим independent completion put, затем
блокируется неизвестное закрытие. Ruff/diff passed; GUI/Windows/full app suite
не повторялись. Schemas v19/v7/deps прежние, сервер/сеть не включены.
Checkpoint: `feat: preserve selected tasks when stopping schedules offline`.
Цель desktop sync НЕ завершена. Далее late delete/оставшиеся structural/day
случаи, затем durable prepare/queue/receipts/mappings/retire, calendar/category/
AI capture и inbound/merge/rewards. Пользовательские темы не тронуты.


## Продолжение цели: chains/template

Reschedule chains проходят по одному подтверждённому звену, следующие ждут
transition_dependency. Promotion→reschedule больше не создаёт противоречивого
blocked для готового promotion. Ack marker остаётся действителен после
закрытия промежуточного правила последующим подтверждённым переходом; counters
проверяются на монотонность. Добавлен rollover_updated для нового шаблона
последнего current с canonical UUID: before history не переписывается, epoch
как у rollover. Focused 50 passed (4,05 с), итог sync — 593 passed (19,55 с), /tmp/ritm-chain-template-verified.log.
Ruff check/format 8 Python, diff passed; GUI/Windows/full app suite не повторялись.
Следующие незавершённые части: terminal/day/структурные конфликты и durable
prepare/queue/receipt/mappings/retire, calendar/category/AI, inbound/merge/rewards.
Цель desktop sync активна, НЕ завершена. Сервер не начинать.
Checkpoint: `feat: advance sync transition chains and updated templates`.


## Продолжение активной цели: promotion

Добавлены promote_regular wire/intent и atomic effects task/occurrence→regular.
Сохраняется структура root/child/item UUID, epoch+1, проверяются vacancy/CAS/
account day/receipt. Новый sync_promotion_plan связан с current planner через
promotion_bases и acknowledged_promotions; подтверждённый переход освобождает
новое правило для последующих current proposals. Source/target неизвестность,
frozen и противоречивый ack блокируются. SnapshotCollector проверяет typed
entity keys отдельно от node IDs, включая дубли type_changed markers.
Общий sync набор до последнего дополнительного collision test: 591 passed
(19,44 с), /tmp/ritm-promotion-verified.log; итог 592 passed (19,18 с), /tmp/ritm-promotion-final2.log.
Последний collision test уточнён: строгий codec отвергает некорректный rule ID
ещё до вычисления hash/effects, это корректная ранняя граница отказа.
Ruff/diff passed. Полный app suite/GUI/Windows/сеть не повторялись.
Сохранение: `feat: prepare atomic task promotion to regular schedules`.
Цель desktop sync НЕ завершена, остаётся активной. Следующее: свести накопленные
compound chains/template/day случаи, затем durable очередь/mappings/receipts/
retire, calendar/category/AI и inbound/merge с идемпотентными garden awards.
Сервер не начинать. Пользовательские assets/theme_* не тронуты.


## Продолжение активной цели: detach planner

Связан detach contract с HistoryContext.task_bases/acknowledged_detaches.
Выдаёт составное предложение с TaskRecord и transition_change, без записи
или retirement фактов. Проверены неизвестный target/frozen/неверный ack и
переход через atomic effects к подтверждённому snapshot. Обнаруженная попытка
проверять reopened Task как completed Occurrence исправлена generic TaskRecord
UUID mapping. Focused 34 passed (6,38 с), общий sync набор 586 passed (19,30 с), /tmp/ritm-detach-plan-verified.log.
Ruff/diff passed; GUI/Windows/full application suite не повторялись.
Следующее — promotion ordinary/history→regular и остальные T41c блоки;
полная desktop синхронизация НЕ завершена, цель остаётся активной.
Checkpoint commit: `feat: prepare atomic history detachment proposals`.


27 ноября: пользователь подтвердил награды сада за новое remote completion ровно
один раз; первый импорт истории/retry/restart без повторной награды. Требование
зафиксировано в SPEC; реализация inbound/идемпотентного учёта ещё не готова.
Разрешено продолжать до завершения desktop sync; общий результат НЕ достигнут.
Общий baseline: 777 passed/6 GUI deselected (44,27 с),
/tmp/ritm-desktop-sync-baseline.log. Следующий шаг planner promotion/detach
остаётся незавершённым, после него durable/inbound и прочие T41c блоки.


## T41c5c2b2 — checkpoint detach contract, 27 ноября

Пользователь разрешил продолжать всю локальную синхронизацию до серверной части,
в прежнем порядке. Общая задача НЕ завершена; сервер не проектировать сейчас.
Добавлен wire/intent detach_occurrence (occurrence→TaskRecord, epoch+1), pure
plan_detach_effects с known base/receipt/vacant_task_id и неизменной структурой IDs.
Два эффекта: occurrence mark reason=type_changed + ordinary task с прежним root.
Новый reason допускается только для occurrence. Snapshot graph не резервирует
root у type_changed mark: живое новое представление может сохранить тот же ID.
Обычные user_deleted/retention marks сохраняют прежнюю защиту root.
Это контракт и чистые эффекты, НЕ автоматический resolver/enqueue/inbound/SQL.

375 целевых тестов passed (4,89 с), /tmp/ritm-detach-check.log: новый detach,
codec/pages/operations/transitions/intents/outbox. Ruff check/format 6 Python и
diff --check passed. Full suite/GUI/Linux native/Windows/реальная сеть этим
checkpoint не проверялись. Schemas v19/v7/dependencies прежние, личный профиль
не открывался. Новый action/reason расширяет неопубликованный v1, старые строгие
клиенты должны отвергать неизвестные значения, без silent downgrade.

Изменены sync_codec/pages/operations/transitions/sync_intents, test_sync_detach,
STATUS/TASKS/TESTING/SYNC_PROTOCOL. Сохранение: локальный коммит
`feat: define atomic history detachment effects` (ID — git log).
Следующее: завершить T41c5c2b2 — planner promotion/detach и его интеграцию с
известными target bases/UUID maps/frozen/ack guards; затем оставшиеся compound
cases, durable queue/mappings/receipt/retire, calendar/category/AI capture,
приём/первоначальный merge через подменный сервер. До inbound согласовать награды
сада за новые remote completions. Настоящий сервер T41d только после локальной
части. assets/theme_* не включать.


## T41c5c2b1 — atomic reschedule готов, 27 ноября

Сохранён прежний порядок T41 по уточнению пользователя, перестановок этапов нет.
Новый action неопубликованного v1 reschedule_regular: target old rule,
payload new RegularRecord с другим rule UUID. Shared payload_matches_target
сохраняет строгие прежние ID проверки остальных действий в wire/intent.
Applied receipt требует epoch+1. Pure plan_regular_effects при явном новом
vacant_rule_id выдаёт old regular mark + new regular одной revision/epoch,
с тем же root/структурой UUID, без промежуточной ordinary task/дубликата.
Серверную vacancy/owner/CAS/replay/SQL атомарность ещё должен реализовать T41d.

Current planner требует known bases обеих сторон (new явно absent), сначала
согласует old current (put/rollover при необходимости), затем compound command.
Transition_change/acknowledged_reschedules связывают доказательство с одним
исходным фактом. Один похожий snapshot не считается нашим подтверждением;
поздние новые правки не поглощаются. New target после ack использует отдельный
known base, не угадывает его из cross-target receipt. Frozen/retry bytes прежние.
Chains/structural/historical-day/template/terminal cases и promotion/detach ещё
blocked. Полный контракт/границы — SYNC_RESCHEDULE.md.

Schemas tasks v19/garden v7/deps прежние, миграции нет. Новая команда может
явно сохраняться/freeze/читать receipt через storage API; автоматического
facts→durable enqueue/retire/mapping persistence/HTTP/inbound/UI подключения нет.
Send barrier прежний, личный профиль не открывался.

772 passed/6 GUI deselected (47,39 с), /tmp/ritm-reschedule-suite.log.
GUI offscreen 5 passed (45,90 с), native Linux X11 5 passed (44,59 с).
Ruff check/format 6 Python, diff passed. Старое blanket-block ожидание теста
обновлено, детали TESTING.md. Full suite/Windows/Wayland/standalone/визуальный
обзор/релизный аудит/аккаунты/реальный сервер/сеть не проверялись.

Изменены sync_operations/sync_transitions/sync_regular_plan/sync_intents,
новый test_sync_reschedule, test_sync_regular_plan; docs SYNC_RESCHEDULE/
REGULAR_PLAN/HISTORY_PLAN/PROTOCOL/SPEC/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS.
assets/theme_* пользователя не затронуты. Сохранение: локальный коммит
`feat: prepare atomic regular schedule replacement` (ID — git log).
T41c5c2b1 done; T41c5c2b/T41c5c2/T41c5c/T41c5/T41c in_progress.
Следующее точное действие: T41c5c2b2 promotion/detach (ordinary/history↔regular)
с сохранением root и атомарным удалением прежнего представления. Затем chains/
structural/day/template/terminal conflicts, durable prepare/receipt/mappings/
retire и full graph checks; calendar/category/AI после regular. Transport
выключен до полного покрытия; до inbound согласовать награды сада. Сервер/бот/
размещение/публикация отдельно.

## T41c5c2a — current next-step proposals готовы, 27 ноября

Новый integrations/sync_regular_plan.py: одно следующее действие на rule с
известными base/epoch и account calendar day. Offline current completion сначала
put, после проверенного ack — canonical rollover сразу в latest due day, затем
правки нового current. Root/child/item local→server pairs доказываются точным
birth DTO, не случайным fallback. Новая серия create только по явному absent
base+creation provenance, waiting first day допустим. Stop/delete относятся
только к правильному current root; delete-only existing rule после opt-in не
требует прежнего body. Payload terminal null, локальная история прежняя.

Acked prune/restore barrier markers предотвращают вечный repeat при совпадении
финального DTO. Frozen/unknown base/map/root/node/counter/date/occupied guards.
Reschedule/promotion/detach/изменённый промежуточный template и terminal day
conflict остаются blocked; не публикуются половинами. Полный contract/границы —
SYNC_REGULAR_PLAN.md. Shared journal/UUID/codec/counter/node helpers вынесены в
sync_regular_changes, history planner использует их без изменения правил.
TaskStore.prepare_sync_regular: один snapshot binding/facts, расчёт после release.

Нет enqueue/freeze/HTTP/inbound/retire facts/mapping persistence: все факты
remaining, send barrier прежний. Context/owner/server day/ack proofs обязан
обеспечить будущий caller/ledger; DTO не авторизация. Tasks v19/garden v7/deps
прежние, миграции/нового UI нет, личный профиль не открывался.

754 passed/6 GUI deselected (43,76 с), /tmp/ritm-regular-plan-verified.log.
GUI regression offscreen 5 passed (44,88 с), native Linux X11 5 passed (43,88 с).
Последний pure delete-only случай после GUI включён в итоговый unit набор.
Все pytest шага зелёные. Ruff check/format 5 Python, diff passed.
Full suite/Windows/Wayland/standalone/визуальный обзор/релизный аудит/аккаунты/
личные данные/реальная сеть не проверялись.

Изменены новые sync_regular_plan/test_sync_regular_plan, sync_regular_changes/
sync_history_plan/sync_regular_capture; docs SYNC_REGULAR_PLAN/HISTORY_PLAN/
REGULAR_CAPTURE/SPEC/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS.
assets/theme_* пользователя не затронуты. Сохранение: локальный коммит
`feat: plan next regular sync step with canonical rollover` (ID — git log).
T41c5c2a done; T41c5c2/T41c5c/T41c5/T41c in_progress.
Следующее точное действие: T41c5c2b compound resolver promotion/detach/reschedule,
intermediate template/terminal_day_conflict; не обходить блокировки отдельными
put/delete. Затем durable prepare→intent/receipt, mapping/barrier proofs и
retirement, full graph checks. Calendar/category/AI после regular. Transport
до завершения выключен; до inbound согласовать награды сада. Сервер/бот/
размещение/публикация отдельно.

## T41c5c1 — history proposals готовы, 27 ноября

Новый integrations/sync_history_plan.py: pure plan_history(RegularChange tuple,
HistoryContext, expected server generation). Отдельные offline завершения →
OccurrenceRecord по stable slot; явный bijective local/server UUID map для
root/child/item и known base (None — только явно известное отсутствие).
Предложения create/put/prune/restore/delete с исходными revision/epoch,
provenance; blocked/unchanged фиксированы, bodies скрыты в repr. Retention не
возвращает тело, user_deleted требует explicit restore, node resurrection
не допускается обычным rebase. Current root/day/сетка/frozen/type transitions/
unknown base/map блокируют цель. Не invent даты/null/UUID или server counters.

RegularChange/validate вынесены в integrations/sync_regular_changes.py, storage
сохраняет совместимые импорты; pure code больше не зависит от SQL/storage/Qt.
TaskStore.prepare_sync_history читает binding/facts одним snapshot, считает
после release lock. Нет writes/queue enqueue/freeze/HTTP/inbound/retire facts:
все ID остаются remaining, общий send barrier прежний. Настоящие context/owner/
server authority должен проверить будущий caller, DTO не авторизация.
Контракт/границы — SYNC_HISTORY_PLAN.md. Tasks v19/garden v7/deps прежние.

729 passed/6 GUI deselected (41,67 с), /tmp/ritm-history-plan-suite.log.
GUI offscreen 5 passed (46,98 с), native Linux X11 5 passed (44,66 с).
Все pytest шага зелёные. Ruff check/format 4 Python, diff passed.
Full suite/Windows/Wayland/standalone/визуальный обзор/релизный аудит/личный
профиль/аккаунты/реальная сеть не проверялись. Миграции/нового UI нет.

Изменены новые sync_history_plan/sync_regular_changes/test_sync_history_plan,
sync_regular_capture; docs SYNC_HISTORY_PLAN/REGULAR_CAPTURE/CAPTURE/SPEC/
ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS. assets/theme_* не затронуты.
Сохранение: локальный коммит `feat: plan offline history changes against known server state`
(ID — git log). T41c5c1 done; T41c5c/T41c5/T41c in_progress.
Следующее точное действие: T41c5c2 current regular resolver/канонический rollover
с local↔server UUID mapping и атомарными stop/detach/promotion/reschedule.
Затем durable prepare→intent/receipt/retire facts и зависимости. Проверить full
server graph/owner/context и не переписывать frozen; до завершения capture
calendar/category/AI и resolver transport выключен. До inbound согласовать
награды сада. Сервер/бот/размещение/публикация отдельно.

## T41c5b — история повторов и восстановление готовы, 27 ноября

sync_regular_capture хранит OccurrenceRecord before/after с исходным rule/day/
history ID/completion date. History reopen или deadline атомарно отделяет
membership; recomplete/restart оставляет ordinary с прежними UUID. Current
серия не меняется. Tiny sync_regular_roots сохраняет rule/day/root после stop/
detach/delete/purge. Ordinary правки после stop записываются root_save. Delete
без тела, root_restore явный; current restore не запускает серию, historical
restore остаётся occurrence. Current subtree restore отдельно помечен для
будущего epoch barrier. Ошибки откатывают facts/lineage/дерево/даты/trash/garden.

Tasks v19: journal расширен CHECK/day, новая lineage таблица. V18 migration
атомарно сохраняет seq/UUID/anchor/JSON/frozen queue и восстанавливает доступную
lineage из snapshots; неизвестную не выдумывает (границы SYNC_REGULAR_CAPTURE.md).
Архивы v9–18 поддержаны. Public backup/import чистят roots только в staging,
internal pair rollback сохраняет. Source не читает journal/roots. Capture default
off и origin guard прежние; сеть/UI подключения/inbound не включены. Garden v7/
dependencies прежние; личный профиль не открывался.

699 passed/6 GUI deselected (39,67 с), /tmp/ritm-history-verified.log.
13 focused passed (1,80 с); дополнительный paired rollback — отдельный passed.
GUI offscreen 5 passed (47,36 с), native Linux X11 5 passed (46,93 с).
Ruff check/format 12 Python, diff passed. Первые неверные ожидания новых тестов
исправлены, детали TESTING.md. Full suite/Windows/Wayland/standalone/визуальный
обзор/релизный аудит/личные данные/реальная сеть не проверялись.

Изменены sync_regular_capture/sync_capture/sqlite/recurrence/sync_intents/backup,
новый test_sync_history_capture, migration_support/test_sync_intents/source/
profile_backup/ui_recurrence_scenario; docs SYNC_REGULAR_CAPTURE/CAPTURE/STORAGE/
SOURCE/SPEC/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS. assets/theme_* не тронуты.
Сохранение: локальный коммит `feat: capture history detachment and regular task restoration`
(ID — git log). T41c5b done, T41c5/T41c in_progress.
Следующее точное действие: T41c5c resolver facts→occurrence/typed intents с
сохранением промежуточных offline completion, local/server UUID mapping,
переходами типов, известным base/epoch и зависимостями. До resolver pending facts
блокируют next_sync_sendable. Затем category/calendar/AI paths. До inbound
согласовать награды сада. HTTP/сервер/бот/размещение/публикация отдельно.

## T41c5a — переходы current regular надёжно сохраняются, 27 ноября

Новый storage/sync_regular_capture.py: immutable local RegularChange с typed
before/after, seq/UUID/context и anchor последнего ordinary intent. Current
create/edit/completion/prune, promotion/reschedule, rollover/skip, stop с правкой
и delete пишутся с деревом/датами/membership/trash/garden event одной транзакцией.
Три последовательных offline завершения сохраняются по отдельности с исходным
запланированным днём и фактической датой. Delete fact только UUID, без дерева;
локальная корзина прежняя. Одинаковые снимки/waiting activation не дублируются.

Это локальные факты, ещё не готовые Operation: случайный desktop rollover
нельзя отправлять как детерминированный сетевой. Pending regular facts блокируют
next_sync_sendable; просмотр frozen requests остаётся доступен. Capture off и
origin guard прежние. История/detach/ordinary после stop/restore и resolver ещё
впереди. Нет UI подключения/HTTP/inbound/общего серверного пояса/аккаунтов.

Tasks v18 добавляет одну пустую таблицу атомарно, сохраняет флаг v17 (обычно off).
Backup/import чистят journal/sequence перед прочей sync metadata только в staged
copy; источник прежний, аварийный paired rollback сохраняет исходные факты.
Архивы v9–17 поддержаны, garden v7/dependencies прежние.
Контракт и границы — SYNC_REGULAR_CAPTURE.md.

685 passed/6 GUI deselected (35,69 с), /tmp/ritm-regular-capture-final.log.
Offscreen 22 passed (17 logic+5 GUI, 45,84 с), native Linux X11 5 GUI passed
(42,77 с). Ruff check/format 14 Python, diff passed. Первоначальные два сбоя
тестов и исправления записаны в TESTING.md. Full suite/Windows/Wayland/
standalone/визуальный обзор/релизный аудит/личный профиль/реальная сеть не проверялись.

Изменены sync_regular_capture/sqlite/recurrence/sync_capture/sync_intents/
sync_outbox/backup, migration_support/test_sync_regular_capture/test_profile_backup/
test_recurrence/ui_recurrence_scenario/test_sync_source/test_sync_intents;
docs SYNC_REGULAR_CAPTURE/CAPTURE/STORAGE/SOURCE/OUTBOX/SPEC/ARCHITECTURE/
DEVELOPMENT/TASKS/TESTING/STATUS. assets/theme_* пользователя не затронуты.
Сохранение: локальный коммит `feat: persist local regular task transitions for sync`
(ID — git log). T41c5a done; T41c5/T41c in_progress.
Следующее точное действие: T41c5b, покрыть history edits/reopen/detach и ordinary
после stop/restore с сохранением local UUID/дат/корзины; затем resolver facts
в occurrence/готовые intents с зависимостями и known bases. Календарь/категории/
AI пути после regular. Transport до полного покрытия выключен; до inbound
согласовать награды сада. Сервер/бот/размещение/публикация отдельно.

## T41c4 — opt-in capture обычных задач готов, 27 ноября

storage/sync_capture.py + TaskStore: явный флаг и UUID presence, обычные create/
put/complete/prune/delete/restore с деревом/completion date/trash/garden journal
одной транзакцией. Последовательные intentions зависят от предыдущего той же
цели, frozen bytes неизменны. Retained/local-only завершённая история не
возвращается от rename, reopening явный. Origin guard вложенный, connection-local,
без подавления локального восстановления из корзины. Legacy explicit API при
capture on отклоняется во избежание двойной записи.

Tasks v17: две пустые таблицы, default off; подключение/UI/HTTP/inbound не включены.
Regular lineage deferred, включая новый слот и stop; категории/календарь/полные
AI-сценарии пока не заявляются. Backup/import очищают новые metadata только в
staging, source прежний, аварийный pair rollback сохраняет флаг/UUID/queue.
Garden v7/dependencies прежние. Контракт и ограничения — SYNC_CAPTURE.md.

667 passed/5 GUI deselected (33,56 с), /tmp/ritm-sync-capture-verified.log.
GUI tasks capture off/on + backup/regular: offscreen 4 passed (35,95 с), native
Linux X11 4 passed (35,25 с). Ruff/format 12 Python, diff passed. Full suite/
Windows/Wayland/standalone/релизный аудит/аккаунты/сеть/личный профиль не проверялись.
Автоматические GUI-сценарии, отдельного визуального обзора не было.

Изменены sync_capture/sqlite/recurrence/sync_intents/backup, migration_support,
новый test_sync_capture, test_sync_source/intents/profile_backup/task_ui и
ui_scenario; docs SYNC_CAPTURE/STORAGE/SOURCE/OUTBOX/SPEC/ARCHITECTURE/DEVELOPMENT/
TASKS/TESTING/STATUS. assets/theme_* пользователя не включаются.
Сохранение шага: локальный коммит `feat: capture opted-in ordinary task changes for sync`
(ID — git log). T41c4 done, T41c in_progress.
Следующее точное действие: T41c5, сначала ограниченный capture regular current/
history/rollover/stop/detach по SYNC_TRANSITIONS, затем календарь/категории и
проверка всех AI-путей. Transport до полного покрытия выключен. До inbound
согласовать награды сада за новые удалённые выполнения. Сервер/бот/размещение/
публикация отдельно, без создания закрытого репозитория сейчас.

## T41c3 — заморозка запросов и подтверждения готовы, 26 ноября

Новый storage/sync_outbox.py: SyncBase/FrozenRequest + TaskStore API freeze/get/
list/save_receipt/next candidate. Operation BLOB/hash неизменяемы; same ID retry
читает те же bytes, другое основание не переписывает запрос. Явный known base
или applied ancestor той же цели; cross-target receipt не становится основанием.
Rejected/unprepared зависимости и FIFO голова блокируют более поздние отправки.
Receipt связан с op/device/server/hash/counter, identical idempotent,
противоречие не заменяет первый результат. Никакого HTTP/task apply/награды сада.

Tasks v16 добавляет sync_outbox одной DDL транзакцией, context/intents прежние.
Общий _read_intent переиспользуется, архивы v9–15 поддержаны. Sanitize копии
очищает outbox перед intents/binding; source untouched, internal pair rollback
сохраняет frozen bytes. Garden v7/dependencies прежние. Источники/автопривязка/
UI capture не включились от миграции, рабочий профиль пользователя не открывался.
Контракт/границы — SYNC_OUTBOX.md. UI подключения/owner/auth/сервер/сеть впереди.

650 passed/5 GUI deselected (31,62 с), /tmp/ritm-sync-outbox-verified.log;
GUI backup+regular offscreen 2 passed (12,90 с), native Linux 2 passed (12,33 с).
Все pytest зелёные; Ruff/format 9 Python, diff passed. Full suite/Windows/
Wayland/standalone/релизный аудит не запускались. assets/theme_* прежние.

Изменены новый sync_outbox/test_sync_outbox, sqlite/sync_intents/backup,
migration_support/test_sync_intents/test_sync_source/test_profile_backup,
docs SYNC_OUTBOX/STORAGE/SOURCE/PROTOCOL/SPEC/ARCHITECTURE/DEVELOPMENT/TASKS/
TESTING/STATUS. Локальный коммит `feat: freeze sync requests and persist verified receipts`
(ID — git log). T41c3 done, T41c in_progress. Следующий шаг T41c4 — opt-in capture
обычных task mutations одним transaction с intentions/dependencies, preserve
unbound behavior и origin guard против feedback входящих/restore. Без реальной
сети, до полноценного capture regular/calendar/всех путей не включать transport.
До inbound согласовать награды сада за новые выполнения с другого устройства.
Реальный сервер/размещение/публикация отдельно.

## T41c2 — source adapter готов, 26 ноября

Новый storage/sync_source.py: TaskStore.read_sync_source/prepare_sync_preview.
Одно read BEGIN фиксирует roots/trees/completion dates/категории/recurrence/
календарь, DTO проверяются после освобождения SQLite read-lock. Снимок не
читает trash.before/after/files/credentials/binding/queue/focus/garden; skipped
тела вообще не загружаются, future templates входят в regular. History сохраняет
stored rule/day/Task ID/date, reopened/ручной deadline идут ordinary. Нет
автопривязки, генерации повторов, изменений профиля/очереди или отправки.

Исправлена только membership текущего экземпляра при stop/current archive:
его завершённое тело после отключения/restore ordinary, без удаления задач/
дат/старых исторических slots. Старые неоднозначные orphan rows читаются как
сохранены, не угадываются; забытые при permanent purge UUID не выдумываются.
Полный capture/detach при работе с уже подключённой историей ещё впереди.
Контракт/границы — SYNC_SOURCE.md. Новых схем/dependencies нет (v15/v7).

565 passed/3 GUI deselected (26,24 с), /tmp/ritm-sync-source-complete.log;
regular GUI offscreen 1 passed (7,08 с), native Linux 1 passed (7,23 с).
Ruff/format 4 Python, diff passed. Ранний отказ был неверным ожиданием теста
после purge, исправлен; детали TESTING. Full suite/Windows/Wayland/standalone/
личный профиль/сервер/реальная сеть не запускались. assets/theme_* прежние.

Изменены новый sync_source/test_sync_source, sqlite/recurrence и docs
SYNC_SOURCE/STORAGE/PROTOCOL/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS.
Локальный коммит `feat: read consistent local sync source snapshots` (ID — git log).
T41c in_progress, T41c2 done. Следующий шаг T41c3 — prepare/freeze Operation из
намерения, persisted receipts/dependencies/retry в локальных транзакциях и
санитизация backup; без HTTP/inbound. Затем полный capture/worker/common zone/
history migration/reopen. До inbound согласовать награды сада за новые выполнения
с другого устройства. Сервер/размещение/публикация отдельно.

## T41c1 — локальное хранение намерений готово, 26 ноября

Tasks v15 автоматически создаёт/migrates sync_binding и sync_intents/index.
Три context UUID, никаких токенов/паролей/телефонов/Telegram ID. Намерения ещё
не сетевые Operation: canonical desired entity, null для delete/stop, порядок,
immutable ID/retry/conflict/dependency. Binding не меняет контекст молча.
Ограниченный update_task_and_enqueue для ordinary root сохраняет task/date/
garden event/intent одним BEGIN/rollback. Старые API/QML пока не capture-ят;
нет UI подключения/сети/freeze/входящих. Контракт — SYNC_STORAGE.md.

Создание/импорт архива очищают только validated staged metadata/sequence,
secure_delete/VACUUM убирают её из SQLite-файла архива. Источник unchanged;
internal before-copy аварийного pair restore не очищается, очередь сохраняется
при сбое. После успешного restore binding/queue пустые, пояснение в диалоге.
Legacy archives v9–14 поддержаны, garden v7/dependencies прежние.

547 passed/5 GUI deselected (25,54 с), /tmp/ritm-sync-storage-complete.log;
offscreen backup GUI 1 passed (7,00 с), native Linux 1 passed (5,92 с),
снимок осмотрен. Ruff/format 11 Python, qmllint Main.qml, diff passed.
4 baseline legacy-fixture failures подтверждены до v15, исправлен состав
synthetic старых схем без ослабления production guard. Ранние новые тестовые
ожидания seed исправлены; подробности TESTING. Full suite/Windows/Wayland/
standalone/сервер/личный профиль не запускались. Исходные assets/theme_* прежние.

Изменены новый storage/sync_intents, sqlite/backup/Main.qml, новый test_sync_intents/
migration_support, test_profile_backup/recur/pomodoro/assistant_drafts/mail_proposals/
garden_events и docs SPEC/SYNC_STORAGE/PROTOCOL/ARCHITECTURE/DEVELOPMENT/TASKS/
TESTING/STATUS. Локальный коммит `feat: persist local sync intents and sanitize profile backups`
(ID — git log). T41c in_progress, T41c1 done. Следующий шаг T41c2 — согласованный
read-only source adapter TaskStore→LocalData для initial preview, без отправки.
Затем полный capture/prepare/freeze/receipt/worker. До inbound согласовать награды
сада за новые выполнения с другого устройства. Реальный сервер/публикация отдельно.

## T41b3 — проекция/retention готовы, 26 ноября

Пользователь уточнил: 50 — суммарно ordinary completed + прошлая occurrence-
история; текущие экземпляры активных расписаний сохраняются отдельно даже
выполненными, как шаблоны. Новый integrations/sync_projection.py — pure
LocalData/project_local/retain_cloud, не источник TaskStore и не отправка.

Локальная проекция не экспортирует skipped/deleted/дубли plain current/history,
сохраняет все активные/current templates, предлагает 50 по известным датам.
При большом наборе с неизвестными датами CompletionSelectionRequired требует
выбора; даты не выдумываются. Календарь по ends>=now UTC−30 суток, future/live
сохраняются; для вытесненного корня только title/ID, явно удалённый теряет и блок.
LocalExclusion — отчёт, не сетевое удаление. Входные DTO неизменны.

Cloud-план требует отдельного серверного completion-order, не revision/часов
устройства. Возвращает эффекты одной ревизии: retention marks без тел и с тем же
epoch, очистку captions, block user_deleted+epoch при удалённом корне. Повтор
над уже очищенным результатом no-op. Реального SQL/ledger/order/owner/WAL/сети нет.
Правила/ограничения — SYNC_RETENTION.md; исходная локальная история не режется.

485 passed/1 GUI deselected (3,66 с), /tmp/ritm-sync-retention-final.log;
Ruff check/format двух Python, diff passed. Все прогоны шага зелёные. GUI/Windows/
сборка/реальный профиль не проверялись, pure модуль пока не подключён к app.
Tasks v14/garden v7/deps и assets/theme_* прежние. Изменены новый module/test,
SPEC/SYNC_PROTOCOL/SYNC_TRANSITIONS/RETENTION/ARCHITECTURE/DEVELOPMENT/TASKS/
TESTING/STATUS. Локальный коммит `feat: project sync data and plan cloud retention`
(ID — git log). T41b/T41b3 done. Следующий точный шаг T41c1 — модель служебных
таблиц для несетевых намерений/привязки поколения и миграция с rollback/backup,
без ключей/паролей и без реального inbound. Затем source adapter/prepare/freeze/
очередь/common timezone/history/reopen; до inbound согласовать награды сада за
новые выполнения с другого устройства. Сервер/размещение/публикация отдельно.

## T41b2b3 — история регулярности и общий пояс готовы, 26 ноября

Пользователь принял единый пояс аккаунта из настроек: предложить пояс компьютера
при подключении, не менять в поездках. Codec: CalendarRecord и OccurrenceRecord
с отдельным стабильным ID по (rule_id, scheduled day), прежним completed Task;
null completion date не выдумывается. removed/occurrence имеет root_id без текста.
Pages требует один общий пояс при активных regular, проверяет историю/сетку/
дубли, старые snapshots без активных правил совместимы. Operations поддерживает
историю, calendar только create/put.

Новый sync_transitions.py строит pure планы двух связанных эффектов одной
ревизии для rollover/stop/delete; точный before revision/epoch, checked receipt,
день общего пояса, неизменный template. Завершённый слот сохраняется в истории,
пропущенный даёт только retention mark; stop оставляет ordinary Task, delete
порождает только marks. Реального SQL/replay/owner/очереди нет. SYNC_TRANSITIONS
определяет зависимые локальные intentions до freeze; уже отправленный запрос
не переписывается, старая offline история не должна теряться.

462 passed/1 GUI deselected (3,45 с), /tmp/ritm-sync-effects-verified.log;
Ruff/format 6 Python, diff passed. Один ранний отказ теста — старый regular
снимок без нового обязательного calendar_settings; обновлён, детали TESTING.
12 entity-векторов/4 страницы, новый полный regular_history. GUI/Windows/
сервер/сеть/личный профиль не запускались. Tasks v14/garden v7/deps прежние,
UI/локальный случайный генератор не подключён к новым планам/поясу.

Изменены sync_codec/operations/pages, новый sync_transitions/test, test_sync_pages,
2 entity JSON + regular_history page/README; docs SPEC/SYNC_ENTITIES/PAGES/
OPERATIONS/TRANSITIONS/PROTOCOL/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS.
assets/theme_* не менялись. Локальный коммит `feat: define recurring history and coordinated sync effects`
(ID — git log). T41b2/T41b2b/T41b2b3 done, T41b in_progress. Следующий шаг
T41b3 — чистая проекция/retention: 50 завершённых суммарно task+occurrence,
30 суток календаря, без skipped/дубля current; локальную историю не удалять.
Затем T41c runtime intents/outbox/inbox/common timezone/history migration/reopen;
до inbound согласовать награды сада за новые выполнения с другого устройства.
Реальный сервер/размещение/публикация отдельно.

## T41b2b2 — страницы полного снимка готовы, 26 ноября

Новый sync_pages.py: SnapshotEntry/Page/Snapshot и временный Collector. Одна
цепочка имеет server/read/set_revision/total, непрерывный offset/курсоры без
циклов. Ошибка очищает staging и запрещает его дальнейшее использование;
finish недоступен до конца. Проверены уникальные UUID/граф категорий/календаря,
отсутствие дубля current regular как plain task и противоречащих tombstone.
Лимиты 50/страницу, 2 МиБ/страницу, 10000 записей/32 МиБ суммарно; отказ без
усечения/выдачи части. Снимок не применяет изменения и не удаляет локальные данные.

Общий JSON boundary перенесён из sync_operations в _sync_wire, публичный формат
операций/квитанций прежний. Три новых примера/tests/test_sync_pages.py, контракт
SYNC_PAGES.md. Проверки: 431 passed/1 GUI deselected (3,23 с),
/tmp/ritm-sync-pages-verified.log; Ruff check/format четырёх Python, diff passed.
Два ранних отказа были из-за одинакового UUID независимых блоков в новом тесте,
правильно обнаружены; исправлен новый пример, детали TESTING. GUI/Windows/
сервер/личный профиль/сеть не запускались, runtime ничего не импортирует.
Tasks v14/garden v7, зависимости, пользовательские данные/assets/theme_* прежние.

Изменены новые _sync_wire/sync_pages/test_sync_pages/fixtures(sync_pages),
sync_operations (извлечение helpers), docs/SYNC_PAGES/ARCHITECTURE/DEVELOPMENT/
SYNC_PROTOCOL/TASKS/TESTING/STATUS. Локальный коммит
`feat: validate and stage paginated sync snapshots` (ID — git log).
T41b2b2 done; T41b2b in_progress. Следующее точное действие T41b2b3 — контракт
истории регулярности (rule_id,day)/согласованных эффектов и общей календарной
даты/зависимостей. Затем T41b3 проекция/retention; runtime owner/CAS/outbox/
inbox/старые снимки и сервер впереди. До inbound согласовать награды сада за
новые выполнения с другого устройства. Размещение/публикация отдельно.

## T41b2b1 — операции/квитанции завершены, 26 ноября

Готов pure integrations/sync_operations.py: строгий Operation/Receipt,
постоянные op/device/server UUID, строковые base revision/epoch, canonical hash.
Квитанция без payload/текста, проверяются связь и положительный переход revision/
epoch. Delete/stop — null; prune — только оставшееся дерево и барьер; restore
явный. rollover_record даёт детерминированный rule/day root и потомков с пустыми
отметками, проверяется правильный день. Источник не меняется. Это кандидат,
не реальный межустройственный генератор: desktop по-прежнему использует старые
случайные ID, функции не подключены к приложению.

Четыре пары синтетических JSON и tests/test_sync_operations.py. Контракт с
границами — docs/SYNC_OPERATIONS.md. 384 passed/1 GUI deselected (3,15 с),
/tmp/ritm-sync-ops-verified.log, Ruff check/format двух Python, diff passed.
Промежуточный отказ был у теста prune с неверной суммой весов, исправлен через
доменную функцию, детали TESTING. GUI/Windows/сервер/реальная сеть не запускались.
Нет миграций/зависимостей/работы с личным профилем; tasks v14/garden v7 прежние.

Изменены новый module/test/fixtures(sync_operations), docs/SYNC_OPERATIONS,
ARCHITECTURE/DEVELOPMENT/SYNC_PROTOCOL/TASKS/TESTING/STATUS. assets/theme_* прежние.
Локальный коммит `feat: define sync operations and receipt validation` (ID — git log).
T41b2b in_progress, T41b2b1 done. Следующее действие T41b2b2 — страницы/курсор/
ревизия набора/согласованные эффекты. Реальный ledger/owner/CAS, общая дата,
история по (rule_id,day), зависимости офлайн-операций и применение — впереди.
Затем T41b3 проекция/retention, T41c outbox/inbound. До inbound согласовать
награды сада за новые выполнения с другого устройства. Сервер/публикация отдельно.

## T41b2a — формат регулярности завершён, 26 ноября

Чистый sync_codec дополнен RegularRecord: отдельный UUID правила, первый день,
интервал, текущий день и вложенный TaskRecord. Проверены кратность расписанию,
отдельные идентификаторы, отсутствие deadline и лишних/локальных полей.
removed/regular — только метаданные остановки, без текста и без retention.
Добавлены два синтетических JSON (всего 10) и tests/test_sync_recurrence.py.
Старые восемь векторов неизменны. Это дополнение неопубликованного v1; старый
клиент должен отказать на незнакомом kind, а не терять регулярность молча.

279 passed/1 GUI deselected (2,74 с), /tmp/ritm-sync-regular-final.log;
Ruff check/format двух Python, diff passed. Первый отказ нового теста —
неверный ожидаемый заголовок fixture, исправлен, детали TESTING. GUI/Windows/
реальный сервер не запускались, чистый кодек не подключён к приложению.
БД tasks v14/garden v7, зависимости, профиль и assets/theme_* прежние.

Изменены sync_codec.py, новый test_sync_recurrence.py, fixtures/sync/README
и два JSON; docs/SYNC_ENTITIES/SYNC_PROTOCOL/SPEC/ARCHITECTURE/DEVELOPMENT/
TASKS/TESTING/STATUS. Локальный коммит `feat: encode recurring task sync aggregates`
(ID — git log). T41b2 in_progress, T41b2a done. Следующее точное действие —
T41b2b: конверты операций/квитанций/страниц и регулярные rollover/off/delete,
история по (rule_id,day), общая дата/дедупликация. Кодек не решает эти вопросы:
desktop пока создаёт случайные UUID, настоящего обмена нет. Затем T41b3 —
проекция/retention без skipped и дублей текущего корня. До inbound T41c отдельно
согласовать награды сада за новые выполнения с другого устройства.

## RPT01 — регулярные задачи готовы, 26 ноября

Пользователь выбрал: каждый N-й день по фиксированному расписанию; пропущенный
повтор заменяется следующим без просрочки и накопления. В форме задачи добавлены
флажок, интервал 1–36500 календарных дней и первый день. У регулярного экземпляра
нет deadline. «Параметры → Регулярные задачи» показывает и будущие расписания,
позволяет открыть изменение/отключение. Отключение оставляет обычную задачу;
удаление текущего корня останавливает правило, restore его не перезапускает.

domain/recurrence.py считает актуальный день/клонирует дерево с новыми ID.
storage/recurrence.py атомарно хранит rules/occurrences. Незавершённые прежние
экземпляры скрыты, не уничтожаются (старые связи/файлы/фокус сохранены),
completed остаются в истории. Новый повтор наследует текст/поля/подзадачи/веса,
но не файлы/календарь/фокус — это указано в форме. Worker обновляет при запуске,
refresh/смене местной даты. Сохранение устаревшего пропущенного повтора отвергается.

Tasks schema v14: новая база создаётся автоматически, v13 мигрирует с прежним
garden_source identity; прежние миграции и backup v13/v14 поддержаны. Garden v7
и зависимости прежние. Реальная пользовательская база/данные не открывались.
Изменены domain/recurrence, storage/recurrence/sqlite/backup, ui/tasks, Main.qml,
tests/test_recurrence/ui_recurrence_scenario и SPEC/ARCHITECTURE/DEVELOPMENT/
TASKS/TESTING/STATUS. Пользовательские assets/theme_* не менялись.

Проверки: 63 passed (37,65 с) storage/completion/backup/recurrence с GUI;
garden runtime 12 passed/6 deselected (2,26 с); расширенный compact/off/on/restart
GUI 1 passed (6,81 с). Native Linux с compact/off/on/restart и сохранением категории — 1 passed (6,70 с),
журнал /tmp/ritm-repeat-native-category.log. Ruff/format семи Python, qmllint Main.qml,
diff passed. Осмотрен native-снимок. Full suite/Windows/Wayland/standalone
не проверялись; детали и ранний отказ тестового ожидания в TESTING.

RPT01 done. Локальный коммит `feat: add recurring tasks on a fixed daily schedule`
(ID — git log). Следующий шаг T41b2: сначала учесть расписания в контракте sync,
затем конверты операций/квитанций/страниц. Нынешний codec v1 передаёт Task,
не правила повторов: облако/Mini App ещё не реализованы, регулярность не обещана
там до расширения. До inbound T41c отдельно согласовать награды сада.

## UI01 — тема и расположение панели разделены, 26 ноября

По просьбе пользователя приостановлен следующий шаг синхронизации T41b2.
В «Параметры» → «Вид» добавлен независимый выбор «Слева / Сверху» для всех
тем, включая Сумерки и Джунгли. appearance.json хранит panel наряду с theme/scale;
переключение темы и клавиатурный масштаб не сбрасывают панель. Старые файлы
без panel сохраняют прежнее расположение. Узкое/низкое окно временно переносит
панель наверх и возвращает при расширении без перезаписи предпочтения.

Готовы storage/appearance.py, ui/tasks.py, qml/Main.qml; обновлены проверки
оформления/Сумерек и ожидаемые карты настроек в garden/planning-сценариях.
Документы SPEC/TASKS/ARCHITECTURE/DEVELOPMENT/TESTING/STATUS обновлены.
Схемы БД/зависимости/пользовательские данные и assets/theme_* прежние.

Проверки: все 24 случая оформления/Сумерек прошли по совокупности:
23 passed/1 устаревшее ожидание панели, затем исправленный dusk 2 passed.
Отдельно настройки 20 passed; native Linux матрица 6 тем × 2 панели и повторный
запуск — 1 passed (43,92 с). Осмотрены три снимка, Ruff/format, qmllint и diff
passed; подробности и журналы в TESTING. Full suite/Windows/Wayland/упаковка
не запускались. Остальные изменённые garden/planning-сценарии отдельно не запускались.

UI01 done; локальный коммит `feat: separate navigation position from theme`
(ID — git log). Следующее действие — вернуться к T41b2: конверты операций,
квитанций и страниц синхронизации. До inbound T41c согласовать награды сада.

## T41b1 — формат сущностей завершён, 26 ноября

Готов чистый `src/ritm/integrations/sync_codec.py`: task/category/block/removed,
строгие поля и типы, числа строками без потери точности, UTC/микросекунды,
ручные и автоматические веса, удаление без текста. 8 синтетических примеров
и tests/test_sync_codec.py. Точный контракт/ограничения — SYNC_ENTITIES.md.

Проверки: 215 passed in 1.99s (кодек + веса/завершение/календарь), журнал
/tmp/ritm-t41b1-final-compatible.log. Ruff и diff — см. итоговый коммит.
Первая ошибка была в тестовой конструкции NaN, исправлена; детали TESTING.
Нет сети/сервера/реальных аккаунтов/профиля, GUI/Windows не запускались.
Приложение пока не использует модуль; схемы БД/зависимости прежние.

Изменены новый кодек, тесты/fixtures/sync и docs/SYNC_ENTITIES, TASKS, TESTING,
ARCHITECTURE, DEVELOPMENT, STATUS. assets/theme_* не менялись. Локальный коммит:
`feat: define strict sync entity codec` (ID — git log после сохранения).
T41b in_progress, T41b1 done. Следующее точное действие: T41b2 — чистые конверты
операций/квитанций/страниц и их проверки. Затем T41b3 — отбор/retention 50/30.
До inbound T41c согласовать награды сада за новые удалённые выполнения.

Обновлено: 26 ноября 2026 года.

## T41a2/T41a3 — решения приняты, минимальное облачное хранение

Пользователь согласовал отсутствие E2EE/доверие серверу, категории и первичное
объединение с локальным backup/предпросмотром. Затем потребовал минимальные
персональные данные, логин/пароль Ритма через Mini App с регенерацией и
ограничение истории. Ответами отдельно подтверждены: 50 последних завершённых
корней, последний месяц прошедшего календаря (30 суток), локальная корзина
сохраняется, серверных резервных копий нет. Будущие события не режутся по давности.

SYNC_PROTOCOL переписан под эти правила, SPEC теперь содержит согласованные
границы. Одноразовый код старого предложения заменён собственными логином и
паролем; Telegram ID/owner и хеш пароля — необходимые серверные идентификаторы,
не телефон/email/ник/имя/аватар/переписка. Argon2id/соль/лимиты и случайные
логин/пароль, показ пароля один раз; безопасный предлагаемый режим регенерации
отзывает прежние desktop-сессии, не Telegram. Всё пока проект, паролей нет.

Удалённый текст не попадает в облачную корзину, квитанцию или историю версий.
Служебные отметки без текста сохраняются против возврата старого снимка.
Retention не удаляет локальные данные, user_deleted сохраняет их в локальной
корзине/со связанными файлами. Оставшийся календарный блок вытесненного старого
корня может иметь минимальную подпись/связь, без описания/полного дерева.
Активные задачи/будущие события и служебные записи тоже занимают место;
нужны будущие замеры/квота, гарантии конкретного размера сервера ещё нет.
При утрате сервера восстановимы только имеющиеся локальные данные, а новое
поколение сервера не служит приказом очистки desktop.

Проверки: статическая согласованность документов/ID/18 будущих сценариев,
существующие локальные источники, Markdown-fences и diff passed. Сверен
существующий completion_dates в SQLite; прочитаны Telegram/OWASP/SQLite
первоисточники. Это не выполненные SYNC01–SYNC18 и не аудит/работающая
регистрация. Код/БД/профиль/dependencies прежние, runtime/GUI/Windows не
запускались. Реальные логины/пароли/аккаунты/бот/сервер/репозиторий не созданы.

Изменены GLOSSARY и docs/SYNC_PROTOCOL/SPEC/TASKS/ARCHITECTURE/RELEASE_CHECKS/
TESTING/STATUS. Пользовательские assets/theme_* не менялись. Локальный коммит
`docs: minimize Telegram sync credentials and retention` (ID — git log).
T41a/T41a2/T41a3 done; следующий T41b — строгий клиентский контракт/DTO с
удалениями без текста, retention и точностью времени, синтетические тесты.
До inbound T41c отдельно согласовать награды за новые выполнения с другого
устройства. Размещение/закрытый сервер/бот и реальные данные — отдельные шаги.

## T41a1 — предложение синхронизации, ожидает решения

Готов ограниченный шаг планирования: docs/SYNC_PROTOCOL.md с конкретным
предложением защиты/данных/Telegram-входа и привязки устройств, ревизий,
идемпотентности, барьера удаления, offline outbox и backup/restore.
Это НЕ утверждённая схема и НЕ реализованная синхронизация/сервер.
T41/T41a in_progress, T41a1 done, T41a2 todo (решение пользователя).

Нужно согласовать три решения: первый вариант без сквозного шифрования
(сервер/администратор могут читать задачи; HTTPS и шифрованные копии не
скрывают содержимое от сервера), категории как связанный справочник,
первое объединение через backup/предпросмотр/выбор конфликтующих UUID.
TTL/лимиты/7 серверных копий — предложенные значения, не уже проверенные
параметры. Пользователь пока не отвечал; SPEC сохраняет открытый вопрос.

Сверены текущие Task/Subtask/WorkBlock, codec корзины и archive_node/
restore_entry/связи календаря. Предусмотрены частичные удаления, скрытые
блоки удалённого корня, серверный порядок вместо часов устройств и отсутствие
повторного применения квитанции. До inbound T41c отдельно решить новые
выполнения с другого устройства для сада и локальные файлы при удалённом
purge; самовольно политика наград/удаления файлов не менялась.
Новый GLOSSARY.md описывает только уже согласованные понятия, без деталей
реализации. Новые решения не записаны как принятый ADR.

Проверки документации: 8 уникальных T41 ID, 14 будущих SYNC-сценариев,
9 существующих локальных источников, чётные Markdown-fences, статус draft и
разграничение будущих проверок — passed; git diff --check passed.
Прочитаны первичные Telegram/OWASP/FastAPI источники, ссылки в предложении.
Никаких runtime-тестов/GUI/Windows/настоящего входа/аудита не было: код,
БД/профиль/зависимости не менялись. Матрица SYNC01–SYNC14 ещё НЕ выполнена.

Новые GLOSSARY.md, docs/SYNC_PROTOCOL.md; обновлены SPEC/ARCHITECTURE/TASKS/
TESTING/STATUS. Assets/theme_* пользователя целы. Локальный коммит:
`docs: propose Telegram sync protocol for approval` (ID — git log).
Сервер/закрытый репозиторий/бот/секреты/домен не создавались, публикации нет.
Точное следующее действие: получить решение T41a2 по трём пунктам; после
согласования зафиксировать утверждённый вариант, затем T41b (строгий
клиентский DTO и синтетические контрактные проверки). До ответа серверную
реализацию и реальную отправку данных не начинать. Защиту до реализации
требует T41 в TASKS; это не запрос повторного разрешения на обычные правки.

## T40d2 — локальная Ollama в окне помощника

Готов T40d: «Помощник» → «Подключения ИИ» → «Локальная модель (Ollama)».
Список запрашивается явно в worker; выбор модели и активация раздельные,
на запуске нет обращения к серверу. Нет загрузки моделей/API-ключей/новых
настроек на диске. Подключение действует на все операции помощника через
прежний адаптер; подпись окна/истории и scope отличают локальный диалог.
Смена модели/провайдера очищает черновик и отправляемый контекст.

Отмена/ошибка списка не подменяют прежний выбор; успешный список без
активной модели отключает её с явным сообщением и включает тест без модели.
Отключение неактивной Ollama сохраняет ChatGPT/Copilot. Отключение в «Ритме»
не останавливает внешний сервер и не удаляет модели; после перезапуска
выбор повторяется. Пустой список/отсутствующий сервер, ожидание/отмена и
закрытие проверены на fake-транспорте; реальные модели не использовались.

Проверки: все 182 случая исходного набора прошли отдельными завершёнными
частями: подключения 92 passed (18,33 с), ChatGPT GUI 1 passed (5,56 с),
контекст/черновики 89 passed/1 deselected (27,22 с). Первый общий прогон
прерван SIGTERM (exit 143) без отчёта; причина не установлена, его точки
не выдаются за итоговый результат. Логи/команды — TESTING T40d2.
Новый GUI отдельно 1 passed (6,32 с), native Linux xcb 1 passed (6,62 с).
Проверены «Космос», 640×480/150%, реальные нажатия, снимок осмотрен.
Ruff/format 4 Python-файлов, qmllint 3 QML и diff passed. Реальная Ollama/
инференс/Windows/standalone и аудит безопасности не проверены.

Изменены connection.py/assistant.py, ConnectionPane/AssistantDialog.qml;
новый LocalModelPane.qml и два GUI-тестовых файла; обновлены
OLLAMA/ARCHITECTURE/DEVELOPMENT/SPEC/TASKS/TESTING/STATUS. Схемы/зависимости/
lock прежние, assets/theme_* пользователя не менялись. Локальный коммит:
`feat: add local Ollama connection controls` (ID — git log).
API-ключи выделены в необязательный T40e, не блокирующий T41; T23a/T40
остаются in_progress из-за этого будущего расширения. Следующее действие —
подготовить конкретную схему синхронизации/Telegram-регистрации T41 и
согласовать защиту облачных данных до серверной реализации. Сервер не
создавался; отдельный закрытый репозиторий остаётся согласованной границей.
Claude, бабочки и выпускные проверки отложены по прежним указаниям.

## M01 — слияние нового дизайна «Космос»

Разрешены семь конфликтов текущего merge codex/design-refresh (cd82055)
в codex/calendar-events (561df93): SPEC/STATUS/TASKS, Appearance/Main/
GardenPane.qml и ui/tasks.py. Сохранены обе ветки истории и функциональность:
«Обсерватория»/«Мята»/общие контролы из дизайна, «Сумерки» и меню «Параметры»,
широкие строки подзадач, подробные достижения/архив/экспорт сада и помощник
Copilot. Восстановлена единая валидная Appearance с палитрами всех тем,
радиусами Dusk 14/24 и usesSharedStyle. Ссылка GraphiteBackground заменена
на новое имя RitmControlBackground. Временная доступность space для просмотра
совмещена со свободным dusk; достижения/данные сада не менялись.

Пересекающиеся номера D05–D11 ветки дизайна обозначены DR05–DR11 в плане и
соответствующих записях TESTING/истории STATUS. Ничья история не выброшена.
Тесты Dusk учитывают переименование общей боковой панели; тест достижений
выбирает видимую кнопку компактной раскладки, которая в «Мяте» может
включаться из-за общей боковой навигации.

Проверки: основной набор 15 passed/1 failed (163,50 с), навигация/календарь
42 passed/1 failed (63,20 с). Оба отказа — устаревшие предположения GUI-тестов
после общей раскладки; исправлены. Повтор Dusk 2 passed (28,31 с), прогресс
сада 4 passed (38,55 с). Все 59 исходных случаев прошли по совокупности.
Native xcb: оформление/перезапуск 1 passed (19,34 с); осмотрен снимок
«Обсерватории» с НЛО. Отдельная проверка worker: space/dusk/light/dark
выбираются без включения сада и достижения space, passed. Ruff/format,
qmllint всех QML, отсутствие маркеров и diff passed. Временные профили,
без настоящих аккаунтов и запросов к моделям. Windows/full pytest/сборка
в этом шаге не проверялись; прежние результаты дизайн-ветки — история.

Слияние сохраняется локальным merge-коммитом
`Merge codex/design-refresh preserving current application features`
(ID — git log); публикация не выполняется. Включены подготовленные самим
merge файлы дизайна и перечисленные решения; пользовательские untracked
assets/theme_* не добавлены/не изменены. Следующий шаг разработки остаётся
T40d2 (панель локальных моделей); Claude, бабочки и выпускные аудиты отложены.

## T40d1 — локальные модели; Claude отложен

По указанию пользователя Claude T40c отложен, SPEC/TASKS обновлены.
Продолжена оставшаяся часть T40 — локальные модели. Готов ограниченный
адаптер integrations/ollama.py для установленной пользователем Ollama на
127.0.0.1:11434: список моделей, проверка show до передачи задач и пять
операций через общий prepare_text. Remote/не-текстовые модели отклоняются,
ответ проверяется на завершённость/размер/роль/инструменты. Нет установки,
скачивания моделей, API-ключей или автоматического облачного fallback.

HTTP-транспорт только для tags/show/chat, без proxy/redirect; отдельный
поток чтения, отмена/общий deadline/shutdown сокета. Предложение разбирается
прежним парсером и не записывается автоматически. Подробный контракт и
официальные источники — OLLAMA.md. Метаданные проверяются у доверенного
локального сервера; это не гарантия против подменного прокси. Настройки
пользовательского Ollama/системы не менялись.

Проверки: 79 passed (23,14 с), /tmp/ritm-t40d1-final-timeout.log:
fake-адаптер, loopback HTTP с отменой/таймаутом заголовков/тела, общий prompt,
материалы/правки. Ранние 32 unit passed и 79 общего набора passed — TESTING.
Ruff check/format 3 Python-файлов и diff passed. Настоящая Ollama/модель,
Windows и UI выбора ещё не проверены/не подключены; личный профиль,
настоящие модели и платные запросы не использовались. Это не аудит R02.

Новые integrations/ollama.py, tests/test_ollama.py, tests/test_ollama_http.py,
docs/OLLAMA.md; обновлены SPEC/TASKS/ARCHITECTURE/DEVELOPMENT/TESTING/STATUS.
UI, схемы БД, зависимости/lock прежние. Assets/theme_* пользователя целы.
Локальный коммит `feat: add cancellable local Ollama text adapter`
(ID — git log). Следующий шаг T40d2: панель локальных моделей в помощнике —
явно загрузить список, выбрать/активировать/отключить, отдельный scope и
метка диалога, fake GUI/ошибки/отмена/переключение. Не обращаться к серверу
при запуске и не загружать модели автоматически. После T40 остаётся T41;
его конкретную схему защиты облачных данных согласовать до сервера.
Безопасность/выпуск и бабочки по-прежнему отложены.

## T40b2 — Copilot в окне помощника

Готов T40b: «Помощник» → «Подключения ИИ» → GitHub Copilot.
Официальный bundled CLI login открывает браузер, Qt показывает только
проверенный одноразовый код. После входа SDK проверяет аккаунт/модели,
пользователь отдельно выбирает/активирует подключение. Новый CopilotAccount
использует profile/copilot-cli, отдельный COPILOT_HOME/GH_CONFIG_DIR и
--config-dir; отключены builtin MCP/custom instructions. Приложение не
читает токен, stdin DEVNULL не разрешает plaintext fallback. На запуске
никакой вход/SDK-процесс не запускается автоматически.

Работают отмена/таймаут, текстовый адаптер в том же isolated home,
локальное отключение/проверка сохранённого входа. Отключение не удаляет
общую запись keychain CLI и не отзывает разрешение GitHub — это объяснено
в панели. Контекст/черновик очищаются при переключении, история помечает
Copilot отдельно. Модель/выход неактивного ChatGPT не сбрасывают Copilot.
Заголовки/кнопки помощника и подпись планирования учитывают выбранный
сервис. Новая панель безопасно загружается и без connection.

Проверки: финальный затронутый набор 140 passed (39,11 с),
/tmp/ritm-t40b2-final.log. Первые 137 passed/2 failed выявили null bindings
новой панели в старых GUI-сценариях; исправлены, полный набор прошёл.
Дополненный GUI 1 passed (5,42 с), native xcb 1 passed (5,39 с),
проверка кнопок при 640×480/150% 1 passed (6,07 с), итоговый native narrow
1 passed (5,92 с). Ruff/format 9 Python-файлов, qmllint 4 QML, diff и
ignore 2 путей passed. Backup не включает synthetic файлы Copilot.
Настоящий CLI 1.0.2: start/auth status=false/force_stop/loop exit прошли
в temp-профиле без входа или запроса к модели. В ограниченной среде probe
зависал на закрытии asyncio executor; то же воспроизвёл минимальный Python
без SDK, оба примера прошли в обычной среде. Детали TESTING/COPILOT.
Реальный OAuth/запрос/квоты, Windows, standalone и аудит не проверены.

Изменены .gitignore, integrations/copilot.py; новые copilot_account.py,
CopilotPane.qml, три тестовых файла; connection.py/assistant.py и
ConnectionPane/AssistantDialog/PlanningDialog, docs/COPILOT/ARCHITECTURE/
DEVELOPMENT/TESTING/TASKS/STATUS. Зависимости/lock/схемы БД прежние,
assets/theme_* пользователя не тронуты. Локальный коммит:
`feat: connect Copilot account and provider selection` (ID — git log).
Для исходников с optional SDK: `uv run --locked --extra copilot ritm`;
при необходимости сохранить средства сборки добавить --group packaging.
Следующий T40c — проверить официальный способ подключения Claude,
затем реализовать поддерживаемый вариант без платного fallback.
R02–R04/выпуск и бабочки остаются отложенными по указанию пользователя.

## T40b1 — текстовый адаптер Copilot

Готов следующий ограниченный шаг desktop: integrations/copilot.py использует
официальный optional github-copilot-sdk==0.1.32 (pyproject/uv.lock). Общий
контекст пяти операций, только текст, явно выбранная модель; результат
остаётся предложением для существующих парсеров/подтверждения. UI и БД
не менялись; вход и выбор Copilot ещё не доступны.

Реализованы отмена/общий timeout, проверка входа до отправки, запрет
инструментов (available_tools/permission/pre-tool), временные cwd/config_dir,
попытка abort/delete_session/stop и force_stop при отказе/таймауте stop.
Детали и непроверенные ограничения — COPILOT.md. Внешние ошибки не выводятся
с исходным текстом; ambient API-токены не подставляются в SDK-окружение.
Реальный CLI/аккаунт не запускался, квоты/подписка не расходовались.

Проверки: финальные 77 passed (20,72 с), /tmp/ritm-t40b1-regression.log:
fake lifecycle/отмена/таймаут/ошибки, установленный SDK через stub JSON-RPC,
общий контекст, файлы и правки задач. Ruff check/format трёх Python-файлов,
diff passed. Установка extra из lock проверена. Offline sync без packaging
убрал четыре прежних пакета; последующий sync --group packaging восстановил
nuitka 4.2.2, ordered-set 4.1.0, patchelf 0.19.3.0, zstandard 0.25.0.
Новые зависимости скачивались из реестра, запросов к модели не было.
Windows, ручной UI и настоящий CLI не проверены; это не аудит безопасности.

Изменены pyproject.toml/uv.lock; новые integrations/copilot.py,
tests/test_copilot.py, tests/test_copilot_sdk.py, docs/COPILOT.md; обновлены
ARCHITECTURE/DEVELOPMENT/TASKS/TESTING/STATUS. Пользовательские assets/theme_*
не затронуты. Локальный коммит `feat: add optional text-only Copilot adapter`
(ID — git log). T40b остаётся in_progress: следующий T40b2 — изоляция и
проверка CLI-конфигурации без запросов к модели, официальный вход/модели,
затем UI выбора подключения с отдельным диалогом и fake-проверками.
Безопасность/выпуск по-прежнему отложены до готовности desktop.

## T40a — общая подготовка запросов помощника

По просьбе пользователя проверки безопасности/оптимизации R02–R04 и
подготовка выпуска отложены до готовности desktop. Обычные проверки
изменений сохраняются. Бабочки T39f остаются отложенными.

Готов ограниченный T40a: новый integrations/assistant_prompt.py готовит
текстовый контекст/инструкции для create/split/schedule/update/mail.
ChatGPTAdapter использует его, бинарные вложения обрабатывает прежним
способом. История, навык, расписание, снимок задач и выбранное письмо
сохранили прежний формат. Данные/схемы БД, зависимости и UI не менялись.
Это подготовка к Copilot/Claude, а не готовое новое подключение.

Проверки: 95 passed / 2 failed (65,07 с) в наборе контекста/материалов/
навыков/расписания/правок/писем, включая 7 новых случаев. Отказы:
локальный socket запрещён окружением; GUI media не увидел доступную
assistantGenerate. Отдельный повтор с доступным локальным сервером:
2 passed (11,79 с). ChatGPT: 24 passed (6,36 с). Все 121 случая прошли
по совокупности, первый GUI-отказ не скрывается. Дополнительно побайтное
сравнение prompt/instructions с HEAD для пяти операций passed, Ruff и
format пяти файлов, diff passed. Реальных аккаунтов/платных запросов нет.
Windows и ручной интерфейс в этом шаге не проверялись.

Изменены chatgpt.py, новый assistant_prompt.py, новый test_assistant_prompt.py,
импорты test_mail_assistant.py/test_planning.py и ARCHITECTURE/TASKS/STATUS/
TESTING. Пользовательские assets/theme_* не менялись. Локальный коммит:
`refactor: share assistant request context across providers` (ID — git log).
Следующий шаг T40b: подтвердить API закреплённого официального Copilot SDK,
реализовать адаптер с отменой/таймаутом без встроенных инструментов,
затем вход и выбор подключения. Copilot и Claude в UI пока недоступны.

## R01 — границы репозитория; бабочки отложены

По указанию пользователя T39f отложен: времени на бабочек нет. SPEC/TASKS
обновлены, текущий функциональный объём T39 закрыт; эффект не реализовывался.
Выполнен R01: границы desktop/будущего отдельного закрытого сервера,
защитные ignore-правила, первичная проверка локальной истории/состава wheel.
Результат и границы — REPOSITORY_BOUNDARIES.md. 89 коммитов, 1292 blob,
493 исторических пути: совпадений с проверенными шаблонами секретов/опасных
имён нет. 195 бинарных объектов — PNG/JPG; их визуальный обзор перед
публичной отправкой остаётся T31. Личный профиль не открывался; содержимое Git-объектов не
выводилось; отсутствие всех возможных утечек не утверждается.

Проверки: git check-ignore 15 passed; свежий offline-wheel 212 записей,
запрещённых файлов нет, Main.qml совпадает с исходником; diff passed.
Код приложения/данные/зависимости не менялись, runtime-тесты не повторялись.
Изменены .gitignore, SPEC/TASKS/STATUS/TESTING и новый REPOSITORY_BOUNDARIES.md.
Пользовательские assets/theme_* целы. Сервер/репозиторий не создавались,
публикации/переноса кода/переписывания истории не было.
Локальный коммит `chore: isolate repository data and record initial history checks`
(ID — git log). На тот момент следующим действием был R02: локально проверить текущий вход
помощника, хранение/жизненный цикл токенов и состав отправляемого контекста,
на подменах без реальных аккаунтов и платных запросов. Это ещё не выполнено.

## Подготовка выпуска — согласование 25 ноября

Добавлены R01–R04 и RELEASE_CHECKS.md: границы репозиториев/данных,
проверка входа/передач помощника, замеры и оптимизация, оценка ресурсов.
Уточнены T30/T31 и безопасность T41/T42. Сервер планируется отдельно в
закрытом Git-репозитории; перенос/публикация не выполнялись. Массовая
конвертация графики не утверждена без сравнения: основная часть размера
садовых материалов — исходники/макеты, не поставляемые спрайты.

Изменены только TASKS/STATUS/TESTING и новый RELEASE_CHECKS.md. Это план,
не пройденный аудит безопасности/оптимизация/готовая релизная сборка.
Проверка diff/согласованности документов; код/зависимости/данные прежние.
Локальный коммит `docs: plan release security packaging and performance checks`
(ID — git log). Следующий шаг разработки остаётся T39f; подготовительные
проверки R01–R04 и выпуск выполняются отдельными ограниченными задачами.

## D09 — широкие названия подзадач

Название первого и второго уровня занимает отдельную строку с флажком.
Проценты, переименование, файлы и удаление перенесены ниже, в переносимую
панель действий. Изменён только qml/Main.qml и документация. Проверки:
15 passed (10,92 с), native xcb 1 passed (8,19 с), qmllint без предупреждений,
diff passed. Осмотрен снимок широкого окна; правила/данные прежние.
Windows отдельно не проверялась. Локальный коммит:
`fix: give subtask titles a full row above their controls` (ID — git log).
Далее T39f по прежнему плану.

## T39e3 — экспорт участка в HTML/PNG

Готово: «Сад → Экспорт» (↓ в узком окне), автономный HTML для браузера и PNG
всего поля. Immutable Garden фиксируется до SaveFile: переход месяца и
обновление поля не подменяют снимок. Отмена/одноразовый токен, локальный URL,
подстановка/проверка расширения, атомарный temp/fsync/close/replace в worker.
Экспорт не открывает БД; задачи/валюта/квитанции/достижения не меняются.
HTML содержит встроенный PNG, состав/стадии/инвентарь/удобрение и контрольные суммы;
работает без assets, интернета и JS. PNG прозрачный, 2× без сглаживания,
с полными кронами, без выбора/курсора/UI. Контракт — GARDEN_EXPORT.md.

Изменены ui/tasks.py, qml/GardenPane.qml, новые ui/garden_export.py,
tests/test_garden_export.py и ui_garden_export_scenario.py, документы
ARCHITECTURE/DEVELOPMENT/GARDEN_ARCHIVE/GARDEN_EDITOR/GARDEN_EXPORT/TASKS/
TESTING/STATUS. Схемы v13/v7 и зависимости прежние, личный профиль и
пользовательские assets/theme_* не менялись.

Новый набор: финальные **15 passed (14,67 с)**, native xcb **1 passed (9,43 с)**.
Расширенный: 306 passed/1 failed (330,23 с). Отказ GUI-сценария из-за обычного
refresh календаря после искусственного перевода даты: trace подтвердил
очистку общей ошибки refresh после корректного отклонения расширения.
Сценарий теперь дожидается обновления дня до следующей проверки. Все 307
случаев проверены по совокупности; детали/первые заготовки — TESTING T39e3.
Меню 640×480/150%, PNG и HTML (Qt WebEngine без JS/удалённых ресурсов)
осмотрены, artifacts/garden-export-t39e3/. Офлайн-wheel и экспорт из него
проверены. Ruff/format 220 файлов, qmllint и diff passed. Windows/Wayland,
GTK/system SaveFile и standalone отдельно не проверялись.

Сохраняется локальным коммитом `feat: export garden snapshots as offline HTML and PNG`
(ID — git log). **T39e завершён**. Следующее действие — **T39f**: согласованные
отключаемые бабочки после цели месяца; при сверке кода S16 этот косметический
эффект ещё не реализован, поэтому общий T39 остаётся in_progress. T40 и
другие подключения ИИ не запускались в этом шаге.

## T39e2b — просмотр архива и избранное

На странице сада добавлены «Текущий», «Архив» (12 календарных месяцев) и
«Избранное» (до 20). Выбор месяца/звезда/пустые состояния, клавиатура и
компактная панель для 640×480/150%. Архив переиспользует поле, показывает
сохранённые растения/стадии/инвентарь/удобрение, скрывает команды изменения.
Текущий кошелёк явно обозначен. Новая запись в прошлый месяц блокируется
транзакцией GardenStore.execute; прежняя квитанция покупки повторяется
без списания. Метаданные имеют отдельный сигнал, checkpoint не сбрасывает
список. Restore обновляет поколение/выбор; отключение выгружает графику.

Изменены application/garden_runtime.py, storage/garden.py, ui/tasks.py,
ui/garden_editor.py, новый ui/garden_archive.py, qml/GardenPane.qml,
новые тесты/GUI-сценарий архива, проверка транзакционного месяца и ожидание
в прежнем сценарии ротации; документы ARCHITECTURE/DEVELOPMENT/GARDEN_ARCHIVE/
GARDEN_EDITOR/TASKS/TESTING/STATUS. Схемы v13/v7 и зависимости прежние.

Расширенный прогон: **291 passed/1 failed (335,11 с)**; один отказ сравнения
текста ошибки в старом GUI-сценарии ротации. База из него проверена: старый
участок, пустой новый, кошелёк 20 — сохранны. Уточнено ожидание свободного
worker после снимка окна; окончательные повторы: offscreen 1 passed (15,53 с),
native xcb 1 passed (12,69 с). Все 292 случая прошли по совокупности,
первоначальный отказ не скрыт (TESTING T39e2b). Новый native-набор архива
4 passed (60,06 с); после финальной компоновки архив/live 2 passed (46,18 с).
Осмотрены широкое/узкое окна, снимки artifacts/garden-archive-t39e2b/.
Ruff check/format 216 файлов, qmllint и diff passed. Личный профиль/аккаунты/
пользовательские assets/theme_* не менялись. Windows/Wayland, самостоятельная
сборка и полный pytest проекта отдельно не запускались.

Шаг сохраняется локальным коммитом `feat: browse garden archives and manage favorites`
(ID — git log). **T39e2 завершён**; следующее действие — **T39e3**: экспорт
одного сада в самостоятельный файл для просмотра и PNG, проверки записи,
переноса/целостности и финальная сохранность архива. Общий T39e ещё в работе.

## T39e2a — автоматическая смена месяца

sync_garden переводит включённый сад в местный месяц после доставки очереди
и допустимого checkpoint. Без фокуса календарь проверяется раз в минуту,
с работающим подтверждённым фокусом — раз в пять секунд. Disabled/error/
recovery/close останавливают таймер. Выключенный участок переводится после
включения без оплаты пропущенного времени. Перезапуск/restore старой копии
не повторяют стартовые награды; возврат часов не переоткрывает закрытый месяц.
Выбор/размещение/продажа в QML сбрасываются при смене месяца, старый конверт
команды отклоняется по ревизии после синхронизации.

Изменены application/garden_runtime.py, ui/tasks.py, qml/GardenPane.qml,
новые tests/test_garden_month.py и ui_garden_month_scenario.py, прежний
сценарий локального месяца test_garden_runtime.py и документация. Новые
7 passed (14,72 с), native xcb 1 passed (10,40 с); окно осмотрено,
снимок artifacts/garden-month-t39e2a/linux-new-month.png (синтетические данные).
Расширенный набор сада/копий/фоновых операций — **287 passed (238,43 с)**;
ограничения — TESTING T39e2a. Ruff check/format
213 файлов, qmllint без предупреждений и diff passed. Схемы v13/v7,
зависимости и личный профиль прежние; пользовательские assets/theme_* целы.

Шаг сохраняется локальным коммитом `feat: rotate enabled gardens with the local calendar`
(ID — git log). Следующее действие — **T39e2b**: read-only просмотр обычных
12 месяцев и отдельного избранного, выбор месяца/отметки с лимитом 20.
Экран архива и экспорт пока не реализованы; T39e/T39e2 остаются в работе.

## T39e1b — хранение месячного архива

Реализованы схема сада v7 (garden_favorites), транзакционная миграция v1–v6,
archive_snapshot, явная rotate_month и команда execute/favorite с прежними
UUID квитанций, проверкой ревизии и поколения источника. Смена месяца,
снимки, отметки и очистка фиксируются целиком. Финансовые журналы/долги/
достижения/квитанции сохраняются. Открытие БД месяц не переводит.
Парный backup валидирует схемы v1–v7 и все снимки/отметки; старая v6 и новая v7
проверены через сохранение/restore, без изменения исходного профиля при preview.

Изменены storage/garden.py, storage/profile_backup.py, новый
tests/test_garden_archive_storage.py, пять старых наборов миграций/backup и
ARCHITECTURE/DEVELOPMENT/GARDEN_ARCHIVE/PAIRED_BACKUP/TASKS/TESTING/STATUS.
Проверки: основной набор 209 passed; отдельные новые/backup 34 passed;
расширенный набор 276 passed/1 failed (195,31 с). Отказ существующего GUI
progress — timeout storage idle после restore; отдельный повтор 1 passed
(32,99 с), причина единичного отказа пока не установлена. Финальный progress + worker restore/closing_restore — 3 passed (60,47 с).
Ограничения — TESTING T39e1b. Ruff/format 211 файлов и diff passed.
Личный профиль/пользовательская графика не менялись. Windows/нативный осмотр
и весь pytest проекта отдельно не запускались.

Шаг сохраняется локальным коммитом `feat: persist monthly garden archive and favorites`
(ID — git log). Следующее действие — **T39e2**: подключить ротацию в worker
по локальной дате с учётом выключенного сада/восстановления фокуса, затем
read-only просмотр архива и управление избранным. Новые операции хранения
пока не вызываются интерфейсом; автоматической смены участка ещё нет.

## T39e1a — модель месячного архива

Завершён ограниченный шаг: `domain/garden_archive.py` задаёт неизменяемые снимки,
переход в пустой новый месяц с сохранением точного кошелька, окно текущего + 11
месяцев и максимум 20 избранных без вытеснения. Повторный месяц/возврат часов
назад ничего не сбрасывает; пропуски не создают награды или длинные цепочки
пустых записей. Журналы выплат/долгов/достижений остаются вне модели.

Изменены: новая модель, `tests/test_garden_archive.py`, `GARDEN_ARCHIVE.md`,
TASKS/ARCHITECTURE/DEVELOPMENT/TESTING и этот статус. Целевые проверки —
**138 passed (4,45 с)**, включая 43 новых случая. Ruff check/format (210 файлов)
и diff проверены. GUI/Windows и полный pytest не запускались: runtime/QML/SQLite
в этом шаге не менялись, личный профиль не открывался.

Сохраняется отдельным локальным коммитом `feat: model monthly garden archive and favorites`
(ID — git log). T39e остаётся в работе. Точное следующее действие — **T39e1b**:
миграция/атомарное хранение отметок и снимков в GardenStore, сохранность
финансовых журналов, совместимость парного backup/restore; план в
`GARDEN_ARCHIVE.md`. До подключения worker автоматическая смена месяца и
экран архива в приложении ещё не действуют. Пользовательские assets/theme_*
не менялись и в коммит не включены.

## D08 — единые «Параметры»

Завершено: «Копии», «Приложение», «Вид», «Компаньон» собраны под одной кнопкой
«Параметры» во всех темах. Помощник остаётся отдельным. Проверены открытие
мышью/Space, стрелки/Enter, Escape/возврат фокуса и повторное закрытие, масштабы
100/125/150%. 48 passed, дополнительные проверки закрытия 2 passed, native
1 passed; подробности TESTING D08. Снимки осмотрены, artifacts/parameters-d08/.
Сохраняется коммитом `feat: group application controls in Parameters menu`
(ID — git log). Далее T39e; данные/схемы/зависимости не менялись.

## D06/D07 — «Сумерки» и проверка оформления

Завершены: «Вид → Тёмная · Сумерки → Применить»; в узком окне «Ещё → Оформление».
Сохранён Графит, добавлен свободный dusk без достижений. Токены/верхняя навигация/
компактное меню/остальные вкладки/формы и активный сад проверены в одном стиле.
Восстановлены выпавшие при merge клавиатура/подробный прогресс сада и общие
контролы. История чата цела; исправлены клики автотестов по обрезанному флажку.
Полный pytest: **689 passed (464,85 с)**. После локальной доводки месяца/footer
достижений: progress+dusk 6 passed (64,40 с), native 1 passed (24,66 с).
Источники/границы рекомендаций Taste/Impeccable — design/dark/DUSK.md.
Изменения сохраняются коммитом `feat: integrate Dusk theme and unify desktop controls`
(ID — git log). Далее T39e. Личный профиль и assets/theme_* не менялись.

## D05 — устранение мигания при фокусировке

Выполнено исправление фоновых checkpoint сада/Pomodoro: внутренняя занятость
worker отделена от публичного busy, фоновые события не запускают восстановление
прокрутки. Одна принятая команда ожидает checkpoint и выполняется в том же worker;
close также сохраняет её перед финальным checkpoint. Целевые 3 passed/native
3 passed, исходное воспроизведение с таймером теперь стабильно. Полный прогон: 682 passed/5 failed (414,60 с); все пять отказов отдельно
воспроизведены с исходным TaskController 9f4f938 и относятся к несогласованностям
QML/контекста чата после merge дизайна (D06), а не исправлению checkpoint.
Коммит шага — `fix: keep focus checkpoints from blocking and scrolling the UI`
(ID — git log). Следующее действие — D06 перед продолжением T39e.
## История ветки дизайна codex/design-refresh

Обновлено: 24 ноября 2026 года.

## DR11 — пролёты в «Обсерватории»

В ObservatorySky.qml два метеора по очереди проходят справа и слева. Левый движется позади заголовков. Металлический НЛО из qml/observatory/saucer.png летит по диагонали, уменьшается и затухает. Результаты — в TESTING DR11. Локальная фиксация — `fix: refine Observatory flybys`. Следующее действие — пользовательский осмотр анимаций в теме «Космос».

## DR10 — просмотр «Космоса»

Меню «Вид» и сохранение настроек разрешают выбор «Космоса» до открытия достижения. Обновлены Main.qml, GardenPane.qml, ui/tasks.py и сценарий сада. Выбор темы через меню на профиле без достижения проверен в Windows и Linux WSL. В WSL прошли все три выбранных теста. В Windows прошли два, сценарий live дважды превысил время ожидания при включении сада. Локальная фиксация — `feat: allow previewing the space theme`. Следующее действие — осмотр темы пользователем.

## DR09 — «Обсерватория»

Тема «Космос» подключена к общей раскладке в Appearance.qml и Main.qml. ObservatorySky.qml и изображения в qml/observatory отвечают за звёздное небо, отклик на курсор и редкие пролёты. RitmControlBackground.qml, RitmDialog.qml, ObservatoryVisitor.qml и диалоги помощника и расписания оформляют окна и интерактивного персонажа. Настройка уменьшения анимаций действует на космические эффекты. Выбор темы по-прежнему доступен после достижения в саду.

Проверки описаны в TESTING DR09. Локальная фиксация — `feat: add the Observatory space theme`. Следующее действие — пользовательский осмотр «Космоса» на рабочем столе.

## DR08 — положение «Помощника»

При видимой боковой панели `Main.qml` сдвигает «Помощник» влево на 24 единицы при 100% с учётом масштаба и минимального отступа от панели. При скрытой панели окно остаётся по центру. Сценарий в `tests/ui_graphite_layout_scenario.py` проверяет совпадение положения в двух темах и переход через порог ширины боковой панели.

Qt offscreen — 1 passed в Windows и 32 passed в Ubuntu WSL. Проверены снимки в `artifacts/assistant-position/`. Локальная фиксация — `fix: shift the assistant toward the center`. Следующее действие — пользовательский осмотр положения «Помощника» в обеих темах.

## DR07 — прокрутка календаря

`CalendarPane.qml` и `PlanningDialog.qml` используют `RitmScrollView.qml`. Он резервирует в «Графите» и «Мяте» ширину полосы прокрутки и зазор справа от сетки, шкалы дня и полей редакторов. Сценарий в `tests/ui_planning_scenario.py` проверяет расстояние при прокрутке и смене масштаба. Снимки из временного профиля — `artifacts/calendar-scroll/`.

В Ubuntu WSL Qt offscreen — 47 passed. В Windows — 45 passed, включая проверку геометрии. Два сбоя записи рабочих часов в Windows воспроизведены на исходном коммите `cc8dabb`. Подробности — TESTING DR07. Локальная фиксация — `cf087b0`. Следующее действие — осмотр месяца и окна «Рабочие часы и расписание» в обеих темах на рабочем столе.

## DR06 — «Мята» в приложении

Светлая тема «Мята» использует раскладку «Графита» во всех разделах и диалогах, включая оформление вкладки «Сад». Переключение через «Вид → Светлая → Применить». В режиме «Как в системе» той же раскладкой пользуются обе палитры.

В `Appearance.qml` добавлена мятная палитра и общий признак оформления. `Main.qml` и компоненты `Ritm*` используют одну геометрию. В интерфейсе «Сада» общая палитра применяется к панели, кнопкам, диалогам и выдвижному меню. Сценарии в `tests/` сравнивают геометрию двух тем в открытых окнах. Проверки и снимки описаны в TESTING DR06.

Qt offscreen — 24 passed в Windows и 109 passed в Ubuntu WSL. Нативный показ окон и установщики требуют отдельной проверки. Локальная фиксация — `feat: add Mint using the shared theme layout`. Следующее действие — пользовательский осмотр «Мяты» в ветке `codex/design-refresh` и переключение на «Тёмную» при том же масштабе.

## DR05 — варианты светлой темы

«Мята», «Лён» и «Небо» готовы к выбору в ветке `codex/design-refresh`. [Шесть PNG и просмотр](../../design/light/README.md) используют общий макет из `docs/design/dark`. Три формы смещены в рабочую область справа от панели. Код приложения в DR05 не менялся.

Отрисовка и проверка управления прошли в Windows Qt offscreen, 1160×740. Осмотрены все шесть изображений, экспорт тёмных вариантов совпал с сохранёнными PNG. Пройдены qmllint и Ruff. Подробности — TESTING DR05. Локальная фиксация — `5ab81aa`. Пользователь выбрал «Мяту» для DR06.

## D04 — геометрия «Графита»

«Помощник» центрируется в рабочей области, которая начинается справа от видимой боковой панели. `Main.qml` резервирует отдельную полосу прокрутки карточки задачи. `RitmComboBox.qml` рисует скруглённое выпадающее меню с читаемым выделением. Сценарий `tests/ui_graphite_layout_scenario.py` проверяет размещение помощника при изменении ширины, выбор в меню мышью и клавиатурой, Escape и зазор от полосы прокрутки до кнопок.

Итоговые прогоны Qt offscreen дали 20 passed в Windows и 98 passed в Ubuntu WSL. Проверены 100%, 125% и 150%. Снимки — `artifacts/graphite-detail-layout/`, подробности — TESTING D04. Локальная фиксация — `fix: keep Graphite overlays clear of navigation and controls`. Следующее действие — пользовательский осмотр помощника, меню и прокрученной карточки из `codex/design-refresh`.

## D03 — доводка «Графита»

По замечаниям пользователя выровнены нижние панели диалогов, «Помощник» центрирован относительно главного окна, флажки, кнопка удаления, числовые и многострочные поля используют общее оформление. Вкладка «Сад», её навигация и панели используют «Графит». Изменения сосредоточены в QML и сценариях проверки. Правила сада, состояние, спрайты и файлы профиля сохраняют прежний контракт S16.

Проверки проведены в Windows и Ubuntu WSL offscreen. Осмотрены настройки, компаньон, помощник и сад при 100%, 125% и 150%. Снимки — `artifacts/graphite-polish/`, результаты — TESTING D03. Локальная фиксация — `fix: polish Graphite dialogs and garden styling`. Следующее действие — пользовательский осмотр обновлённых диалогов и вкладки «Сад» в ветке `codex/design-refresh`.

## D02 — «Графит» в приложении

Пользователь выбрал «Графит» с боковой навигацией. На ветке `codex/design-refresh` палитра и общие QML-компоненты применены к задачам, календарю, статистике, материалам и связанным диалогам. В компактном окне навигация переносится вверх. На этапе D02 сад открывался в прежнем оформлении. В задачах показан прогресс текущей недели, независимо от недели, открытой в статистике. В Windows временный файл настроек темы закрывается до атомарной замены.

Изменены QML-палитра, главное окно, общие элементы управления и стили связанных панелей. `src/ritm/storage/appearance.py` отвечает за сохранение темы, `src/ritm/ui/tasks.py` передаёт сводку текущей недели. Итоговые прогоны offscreen — 84 passed в Ubuntu WSL, 7 passed в Windows. Подробности в TESTING D02. Скриншоты работающих вкладок и формы сохранены в `artifacts/graphite/`. Локальная фиксация приложения — `9101dae`. Следующее действие — пользовательский осмотр «Графита» из ветки `codex/design-refresh` через «Вид → Тёмная → Применить».

## D01 — варианты тёмной темы

Ветка `codex/design-refresh` создана от `9fd253a`. Подготовлены направления «Графит», «Сумерки» и «Ночной блокнот» с одинаковыми демонстрационными задачами и формой создания. Снимки и автономный QML-просмотр находятся в [docs/design/dark](../../design/dark/README.md). Доказательства готовности — в TASKS D01. Изменены только макеты и документация. Локальная фиксация — `design: explore three dark themes for Ritm`.

Направление выбрано для D02. Макеты показывают область 1160×740. Проверки Windows offscreen и визуальный осмотр PNG пройдены.
Обновлено: 22 ноября 2026 года.

## Этап

P00, T01–T22 и дополнительные T12a и T17a завершены. Подготовлены четыре условные темы, системный режим, масштаб и клавиатурные действия. T23 в работе, пользователь сообщил, что подключение работает. T24–T27 завершены: чат с локальной историей, предложения расписания, явно выбранные вложения и текстовые навыки. T28 завершён с тремя временными JPG. T29 завершён на статичных картинках. T30–T32 отложены пользователем; текущие I34/I35 этапа T33 завершены. T34/T34a, T35 и T36 завершены. T37 завершён на подменах: чтение Gmail, отдельный вход/просмотр, предложения из выбранного письма, редактор/подтверждение и атомарные связи источников. Настоящий аккаунт ещё отдельно не проверен. T38 отменён 18 ноября: чтение сообщений Telegram исключено, регистрация и Mini App остаются в T41–T42.

## Готовая часть T01

- `pyproject.toml`, `.python-version`, `uv.lock`: Python 3.12, PySide6 6.12.0, pytest 9.2.0, Ruff 0.17.4.
- `.gitignore`: окружение, кеши, секреты, пользовательские базы, локальные данные и сборки исключены.
- `src/ritm/app.py`: настройки приложения, поиск QML относительно модуля, обработка ошибки загрузки, обычный запуск и диагностический `--smoke-test`.
- `src/ritm/qml/Main.qml`: русское стартовое окно и действующая кнопка закрытия. Цвета и композиция временные, финальный дизайн не утверждён.
- `tests/test_startup.py`: запуск обеих точек входа из другой папки с пробелом/кириллицей и временными XDG-каталогами.
- README, DEVELOPMENT, ARCHITECTURE, TESTING, TASKS и PROMPTS приведены к фактическому состоянию.

Исходный README сохранён как описание первоначальной идеи. При расхождении согласованное поведение берётся из SPEC.

## Согласованные границы

Linux достаточен для учебного выпуска; архитектура сохраняет переносимость на Windows. Доступ к Windows не уточнён. Внешние источники этапа H: Gmail T37 реализован на подменах с отдельным входом/выбором/согласием/подтверждением; Telegram как источник сообщений отменён. Внешность компаньона будет выбрана позже, используется временная графика. Изменения объёма и поведения, публикация, удаление личных данных и платные API-запросы согласуются отдельно.

Ориентир готовности учебной работы — около 28 ноября 2026 года; оценки этапов уточняются после ранних экспериментов.

## Проверки T01

- `uv run --locked pytest`: 2 passed.
- Ruff check, Ruff format --check, pyside6-qmllint: без ошибок.
- Qt xcb на Linux Mint 22.3, x86_64, Cinnamon/X11: окно реально показано; осмотрены размеры 1000×680 и 640×480; клик по собственной кнопке закрыл окно.
- Команда uv с `--project` проверена из `/tmp` на реальном X11, код выхода 0.
- `uv build --wheel`: Python-пакет создан, Main.qml включён. Самостоятельная поставка проверена отдельно в T02.
- Исходный ограниченный запуск X11 не имел доступа к дисплею; проверка в разрешённой пользовательской сессии прошла. Системные библиотеки дополнительно устанавливать не потребовалось.

## Запуск пользователем

Из репозитория: `uv run ritm`. Для воспроизведения окружения: `uv sync --locked`. С T08 обычный запуск сохраняет задачи в Qt AppDataLocation (на текущем Linux — `~/.local/share/ProjectRitm/Ritm/tasks.sqlite3`). Для проверки отдельно: `uv run ritm --profile /tmp/ritm-demo-profile`. Без явного --profile диагностический --smoke-test использует временную папку.

Самостоятельная сборка T02 (старое стартовое окно, без текущего UI): `./dist/ritm-linux-x86_64/ritm.bin`. Архив `dist/ritm-0.1.0-linux-x86_64.tar.gz` нужно переносить и распаковывать целиком, вместе с библиотеками.

## Готовая часть и проверки T02

- Группа packaging: Nuitka 4.2.2, ordered-set, zstandard, Linux patchelf; версии сохранены в lock.
- `src/main.py`, `pysidedeploy.spec`, `scripts/build_linux.py`: standalone, QML относительно модуля, временная рабочая spec, 4 задачи компилятора, встроенный libpython, архив и SHA256.
- `ritm.__version__` — единый источник версии для Hatchling и runtime; зависимость runtime от метаданных установки удалена.
- `scripts/check_linux_build.py` и `packaging/linux/Dockerfile.smoke`: проверка переноса в кириллическую папку и Ubuntu-контейнера без Python/исходников/сети.
- Обнаруженная регрессия Nuitka 4.1.1: SIGABRT до Python-кода в кириллическом пути. Воспроизведена командой relocation-only, после обновления до 4.2.2 проверка проходит.
- Финальный архив проверен по SHA256 и распакован в другой кириллический путь. Проверены QML, отсутствие внешних symlink, реальный запуск X11 и повторные relocation/container-проверки, код выхода 0.
- Размер архива 93 383 160 байт; папка около 288 МиБ. Актуальная контрольная сумма рядом с архивом; локальный отчёт проверки — `build/verification.json`.
- Исходники проходят 2 pytest-теста запуска, Ruff и qmllint. Предел поддержки: проверенный Mint/Cinnamon/X11 и Ubuntu 24.04 runtime-контейнер; Windows и Wayland отдельно не проверялись.

## Что ещё не реализовано

Реальное подключение ИИ и готовый компаньон относятся к следующим задачам; проверяемые черновики с локальным подменным адаптером уже доступны. Календарный UI, данные рабочих блоков и связь с корзиной уже реализованы. Основной интерфейс задач, фильтры и базовая корзина уже подключены к SQLite. Крестик скрывает окно в доступный трей; отдельная команда выхода обрабатывает активную фокус-сессию.

Платные API-вызовы не выполнялись. Новых бизнес-функций в T02 нет: это этап упаковки и переносимости. Windows и Wayland не проверены.

## Изменения и Git

Ветка T02 — `codex/linux-build`, основана на `62d73e1` (T01). Фиксация T02 — коммит `feat: package standalone Linux application`; точный идентификатор брать из Git. `.venv`, build/dist, временные файлы компиляции и готовые бинарные артефакты остаются локальными и не коммитятся.

## Точное следующее действие

Параллельная графическая работа T39v: после plants-v1 готовы environment-v1 (66 PNG грунтов/переходов/декора/удобрения) и design-v1 (10 статичных макетов). 19 ноября пользователь выбрал спокойные панели/пиксельный сад, естественный берег и декор на траве/грядке без воды; клетки/привязки зафиксированы в GARDEN_VISUALS/манифесте. Проверки обоих наборов passed, изображения осмотрены. Передача — assets/garden/HANDOFF.md и artifacts/garden/ritm-garden-environment-design-v1.zip. Точное следующее действие в дизайнерском чате — отзыв пользователя на окружение/макеты, затем отдельные тематические палитры и эффекты при продолжении. Никакой код приложения в этом графическом шаге не менялся.

D06/D07 завершены, прежние пять отказов проверок устранены. Следующее действие —
T39e: прочитать SPEC S16, GARDEN_RULES/ECONOMY, domain/garden.py и GardenStore,
PAIRED_BACKUP; выделить ограниченный первый шаг модели месячных снимков и
безопасной ротации. Затем архив текущего + 11 месяцев, 20 избранных и экспорт.
Не пересчитывать награды/не менять экономику/не включать сад автоматически.
Основная БД v13/сад v6, зависимости прежние. Оформление продолжать по DUSK.md;
не терять переключение Графит/Сумерки. T38 cancelled, T30–T32 отложены,
T40–T42 автоматически не начинать.

Технические детали весов зафиксированы в SPEC S03. До заявления поддержки Windows выяснить стенд и выполнить T32. Требования SPEC и границы согласований остаются действующими.

## T03 — результат эксперимента

Исправление: QAction закрытия раньше закрывал Tool-окно, но не завершал приложение, а монитор мог снова показать окно. Теперь closeEvent останавливает монитор, устанавливает closing и вызывает quit; меню приостанавливает монитор. SIGINT/SIGTERM вызывают quit, отдельный heartbeat позволяет Python обрабатывать сигналы Qt-цикла. Три проверки выхода процесса проходят offscreen и X11. Исходные пять native-проверок также прошли повторно.

Ветка `codex/companion-probe`, фиксация `prototype: verify companion window behavior on X11`. `uv run python scripts/companion_probe.py` запускает временного персонажа, правый клик позволяет закрыть. `--verify` открывает собственное проверочное окно, имитирует реальные X11-клики и перенос, проверяет fullscreen и закрывает окна, восстанавливая курсор.

Все пять проверок прошли на Cinnamon/X11: alpha, click-through, верхний слой, перенос, скрытие/возврат при fullscreen. Результат и изображение — локально в `artifacts/t03/`. Код прототипа не подключён к основному приложению и не является готовой реализацией T28. QtQuick-вариант, многомониторность, Wayland и Windows ещё не проверены. Последняя самостоятельная поставка остаётся T02.

## T04 — данные и проверка

`src/ritm/domain/tasks.py`: frozen dataclasses Task, Subtask, ChecklistItem, Category. ID — UUID, списки потомков — tuples. Названия очищаются от внешних пробелов; проверяются непустота, типы, сложность 1–10, положительная timedelta, aware deadline и отсутствие повторяющихся ID во всём дереве. Второй уровень не принимает собственные дедлайны/детей; вес первого уровня пока необязателен до T07. Изменение через dataclasses.replace сохраняет ID и снова валидирует данные.

27 pytest-тестов пройдены, Ruff пройден; native-регрессия выхода и T03 пройдены. Текущая ветка `codex/task-model`, фиксация `feat: add task model and fix companion shutdown`. База и новый UI пока отсутствуют; самостоятельная поставка T02 не пересобиралась, прототип в неё не входит.

## T05 — SQLite-хранилище

`src/ritm/storage/sqlite.py`: TaskStore с явно заданным путём; схема v1 с application_id, категории и общее дерево nodes. Чтение/запись сохраняет UUID, порядок потомков, отметки выполнения, nullable-поля, точные Decimal-веса, длительность в микросекундах и часовой пояс дедлайна. Сохранение всего дерева атомарно; связи и уровни защищены ограничениями и триггерами. Неизвестная версия или чужая база отклоняется без изменения данных.

`tests/test_sqlite_store.py`: 8 проверок, включая повторное открытие в отдельном процессе, обновление, откат конфликтующего дерева, категории, ограничения схемы и диапазон длительности. Полный pytest: 35 passed; Ruff check и format --check пройдены. Все базы временные, пользовательский профиль не затронут.

Ветка `codex/sqlite-storage`, фиксация `feat: persist task trees in versioned SQLite storage` (точный ID — в Git). Хранилище ещё не подключено к QML; выбор пути профиля и UI относятся к T08. Самостоятельная поставка T02 не пересобиралась.

## T06 — выполнение веток

`src/ritm/domain/completion.py`: чистые операции set_completed, add_subtask, add_item. Отметка и снятие отметки родителя распространяются на потомков; изменение нижнего пункта пересчитывает предков, сохраняя соседей. Непустые ветки завершены только при выполнении всех непосредственных детей; пустые остаются ручными. Добавление невыполненного потомка открывает предков. Исходные объекты, UUID, веса и прочие поля сохраняются.

`src/ritm/application/tasks.py`: TaskService выполняет эти операции через TaskStore.update_task. BEGIN IMMEDIATE берётся до чтения; преобразование и запись всего дерева завершаются одной транзакцией. Ошибка команды или записи откатывается. Структура схемы v1 не менялась.

`tests/test_task_completion.py`: 17 проверок сценариев и сохранения, включая искусственную ошибку записи потомков после обновления корня и повторное открытие базы. Полный pytest — 52 passed; Ruff check и format --check — успешно. Ветка `codex/task-completion`, коммит `feat: implement cascading task completion` (ID брать из Git). Изменения не подключены к QML; поставка T02 не пересобиралась.

## T07 — веса и прогресс

`src/ritm/domain/weights.py`: равные доли, ручной набор по UUID, проверка точности и суммы, добавление/удаление с сохранением пропорций до округления, расчёт прогресса. Точность 0,01%, метод наибольших остатков, сумма 100%. Нулевые веса допустимы; завершение определяется всеми ветками. Полная политика — SPEC S03.

`completion.py` и TaskService объединяют изменение дерева с перераспределением весов и выполнением, сохраняют результат атомарно. Все None инициализируются равными долями; смешанные/некорректные веса требуют явного исправления. Схема v1 не менялась, низкоуровневое хранилище по-прежнему точно сохраняет Decimal.

`tests/test_task_weights.py`: 28 новых проверок. Полный pytest — 80 passed; Ruff check/format — успешно. Проверены 0/1/2/3/7/10001 веток, точность при ограниченном Decimal context, нули, остатки округления, ручные ошибки, пропорции, последний пункт, неполная нижняя ветка и сохранение после открытия базы. Регрессионный тест T06 адаптирован к назначению весов при добавлении.

Ветка `codex/task-progress`, коммит `feat: implement subtask weights and progress` (ID — в Git). UI ещё не подключён, личные данные не затронуты; самостоятельная поставка T02 не пересобиралась. Следующий шаг T08.

## T08 — список и карточка задачи

`src/ritm/qml/Main.qml`: список, карточка, форма создания/изменения, два уровня подзадач, переименование, отметки выполнения, редактор весов и сброс к равным. Сложность необязательна, время вводится в минутах, дедлайн — в местном формате ДД.ММ.ГГГГ ЧЧ:ММ либо пустой. Ошибка оставляет форму и ввод; Escape/отмена не сохраняют. Персональные строки отображаются как plain text. Удаления в UI пока нет, корзина — T18.

`src/ritm/ui/tasks.py`: QObject-снимки списка и карточки, валидация полей, последовательный ThreadPoolExecutor. Соединение SQLite создаётся и закрывается в фоновом потоке для каждой команды; результаты приходят через Qt Signal. Ошибка не оставляет busy, повтор команды доступен. Блокировка БД не блокирует Qt-цикл. Основные поля редактируются отдельно от дерева, ID и связанные данные сохраняются. Создание не может перезаписать существующий ID.

`src/ritm/app.py`: путь через QStandardPaths, явный --profile, временный профиль smoke-test; SIGINT/SIGTERM, heartbeat и завершение фонового исполнителя. Новых зависимостей и изменений схемы нет. Дополнительно ограничены крайне малые числовые значения до преобразования в Fraction, чтобы ошибочный ввод не создавал огромные знаменатели.

Проверки: полный pytest — 96 passed; Ruff check/format, qmllint — без ошибок. `tests/test_task_ui.py` и `tests/ui_scenario.py`: формы, ошибки без потери ввода, два уровня, переименование, веса 40/60, прогресс 40→100→60, изменение полей, отмена и новый процесс с той же базой; блокировка SQLite с работающим Qt-таймером, недоступный профиль, запрет перезаписи ID, SIGINT/SIGTERM. Сценарий отдельно пройден на настоящем xcb/Cinnamon, кадры 1120×780 и 640×480 и формы осмотрены; изображения локально в `artifacts/t08/`. Это программные клики Qt и осмотр кадров, не ручная приёмка пользователем.

Ветка `codex/task-ui`, коммит `feat: add persistent task list and editor` (ID — в Git). Все проверки используют временные профили. Самостоятельная поставка T02 не пересобиралась; текущий UI запускать из исходников. Windows и Wayland не проверены. Следующий шаг T09.

## T09 — навигация и удаление

`domain/task_list.py`: поиск по названию/описанию/двум уровням, фильтры категории и выполнения, группы и стабильная сортировка по aware дедлайну. Просрочка — строго deadline < now; равенство остаётся предстоящим. TaskController принимает часы как зависимость, обновляет группы таймером без запроса к БД; список меняется только при отличии результата. Фильтры выбирают первую подходящую задачу, выполнение может оставить открытую карточку вне фильтра с явной подписью.

Main.qml: активные/выполненные/все, категории и поиск, подсветка/подпись просрочки, раскрытие обоих уровней в списке. Категория выбирается либо создаётся в форме задачи, запись категории и задачи атомарна. При ширине <850 карточка занимает основную область, фильтры доступны после «К списку».

Удаление главной задачи и обоих уровней подтверждается и переносит ветку в корзину. SQLite v2 добавляет trash со снимками дерева до/после изменения; JSON-формат v1 сохраняет UUID, Decimal, timedelta и часовой пояс. Изменение активного дерева и запись корзины — одна транзакция; восстановление и удаление записи корзины также атомарны. При последующих изменениях восстановление сохраняет текущие данные остальных пунктов; политика весов — SPEC S08. Конфликт ID или отсутствующий родитель оставляет запись в корзине. Старая SQLite v1 мигрирует транзакционно; неизвестные версии отклоняются. T18 не завершён: вложения/календарь/сессии пока не реализованы, очистки корзины нет.

Проверки: 112 passed, Ruff check/format и qmllint — без ошибок. 16 новых проверок: точная граница срока и часовые пояса, поиск/фильтры, миграция и её откат без изменения исходных байтов, восстановление каждого уровня/зависимостей/нулевых исходных весов, сохранение последующих изменений, коллизия ID, откат ошибки удаления, атомарная категория и сохранение её ID при одинаковых названиях. GUI-сценарий пройден offscreen и в настоящем Cinnamon/xcb: фильтры, создание категории, возврат выполненной задачи, раскрытие дерева, узкая компоновка, отмена удаления, удаление обоих уровней и восстановление, восстановление главной задачи в новом процессе. Кадры осмотрены, локально artifacts/t09/; это программные Qt-клики и визуальный осмотр, не приёмка пользователем.

Ветка `codex/task-navigation`, коммит `feat: add task navigation and recoverable deletion` (точный ID — в Git). Все проверки используют временные профили, личные данные не открывались/не удалялись. Запуск текущего UI — `uv run ritm`; старая поставка T02 не обновлялась. Windows и Wayland не проверены. Следующий шаг T10.

## T10 — данные рабочих блоков

`domain/calendar.py`: frozen WorkBlock(UUID, task_id, starts_at, ends_at), канонические UTC-моменты, фактическая положительная длительность и точность микросекунд. Валидируются aware-даты, диапазон UTC и несуществующие часы DST; повторяющийся час корректно различается. overlaps использует полуоткрытые интервалы; planned_duration суммирует длительности, включая пересекающиеся. block_warnings исключает сам блок и возвращает ID пересечений с любыми задачами и признак окончания после дедлайна.

`application/calendar.py`: CalendarService создаёт/изменяет блок, возвращает предупреждения, считает суммарное время и заново оценивает предупреждения после изменения срока/соседних блоков. Существующий ID блока сохраняется при переносе; смена его task_id запрещена. Срок, ожидаемая длительность, дерево и выполнение задачи не изменяются.

SQLite v3 добавляет task_identities и work_blocks в тот же tasks.sqlite3. Реестр заполняется живыми главными задачами и task_id корзины; FK блока ссылается на постоянную идентичность, а не на удаляемый nodes. При удалении главной задачи блоки сохраняются, обычные запросы скрывают их через JOIN живого корня. Восстановление возвращает их без пересоздания. Создание главной задачи с уже зарезервированным ID отклоняется. Миграции v1/v2 транзакционны; версия/DDL откатываются вместе.

Проверки: `tests/test_calendar_blocks.py`, 22 новых; полный pytest — 134 passed. Ruff check/format — успешно. Проверены валидация и UTC/DST, микросекунды и новый процесс, несколько блоков и независимость от оценки времени/выполнения, глобальные пересечения, перенос без смены ID, пересчёт предупреждения после срока, запросы через границу года и точные края периода, восстановление из корзины, запрет повторного использования ID владельца, миграция v2 с корзиной/её откат, ограничения SQL и откат неудачной записи. Существующие T09-проверки миграции v1 и GUI также проходят.

Ветка `codex/calendar-blocks`, коммит `feat: persist calendar work blocks independently of deadlines` (ID — в Git). Все базы временные, личный профиль не открывался. QML не менялся; календарные блоки ещё нельзя создавать через интерфейс. Реальная графическая проверка и самостоятельная сборка на этом этапе не повторялись; поставка остаётся T02. Следующий шаг T11.

## T11 — календарный интерфейс

`CalendarPane.qml` и вкладки Main.qml: неделя с семью дневными колонками, месячная сетка полных недель, выбор дня и список его событий, предыдущий/следующий период и «Сегодня». Дедлайн показан отдельным ромбом, рабочие блоки — зелёными карточками. Событие открывает выбранную задачу. На узком окне дни компактны, полное содержимое доступно в списке выбранного дня.

Форма «+ Блок» выбирает главную задачу и начало/окончание в местном времени. Ошибки сохраняют ввод, отмена не пишет. Разрешённые пересечения и выход за срок показаны после сохранения и в событиях. Блок через полночь представлен дневными частями, но суммируется один раз; карточка задачи показывает плановое время отдельно от ожидаемого. Неверный порядок начала/конца и несуществующий час отклоняются; повторяющийся час требует смещения.

`ui/calendar.py`: чистые представления периодов, локальный ввод и форматирование; арифметика домена остаётся в T10. TaskController выполняет календарные команды и снимки через существующий executor. После полуночи обновляет отметку текущего дня без автоматического перехода к другому периоду. Перед сохранением проверяется достижимость периода. Схема v3 не меняется, новые пользовательские файлы не создаются.

Проверки: полный pytest — 139 passed; Ruff check/format и qmllint обоих QML — успешно. 5 новых проверок охватывают границы недели/месяца/года, високосный февраль, DST, дневные части, отдельный срок и полный GUI-сценарий с новым процессом. Native xcb/Cinnamon: 1 passed, осмотрены неделя, месяц, узкий вид и форма ошибки. Проверены выбор дня и значение формы по умолчанию, отмена, переход из события к задаче, плановая сумма, предупреждения, корзина/восстановление и обновление дня после полуночи. Кадры — локально artifacts/t11/. Это программные клики и визуальный осмотр, не приёмка пользователем.

`uv build --wheel --offline`: успешно. Проверены Main.qml, CalendarPane.qml и новые Python-модули в wheel; пакет извлечён в отдельную временную папку и оттуда успешно запущен --smoke-test с проверкой фактического пути импорта. Это проверка Python-пакета с имеющимися зависимостями, не новая standalone-поставка. pysidedeploy.spec перечисляет оба QML-файла, самостоятельная поставка всё ещё T02.

Ветка `codex/calendar-ui`, итоговая фиксация `feat: add week and month calendar interface` (ID — в Git). При паузе файлы сохранились, промежуточный checkpoint-коммит тогда не выполнился; текущая фиксация включает весь T11. Личный профиль не открывался, все проверки во временных профилях. Windows/Wayland не проверены. Следующий шаг T12.

## T12 — перенос и длительность мышью

CalendarPane.qml: ручка ↔ переносит блок на другой день, в том числе его часть через полночь. Края прокрутки поддерживают автопрокрутку при таком переносе. Новая DayTimeline.qml показывает фактические часы выбранного локального дня; вертикальный перенос и нижний край меняют время с шагом 15 минут. Пересекающиеся блоки разнесены по полосам, предупреждения подсвечены и доступны в подсказке. У ночного блока на шкале переносится начало в дне начала, растягивается конец в дне окончания; форма ⋯ доступна у любого сегмента.

ui/calendar.py: change_block сохраняет ID/владельца. Перенос между днями сохраняет местные часы, секунды/микросекунды и фактическую длительность; перенос части ночного блока сдвигает весь блок на разницу дат. На часовой шкале шаг — фактически прошедшие 15 минут. День DST имеет 23/25 часов, повторяющиеся часы подписаны со смещением. Форма сохраняет неизменённую точность концов; можно явно выбрать смещение для повторяющегося часа.

TaskController применяет изменения через CalendarService.update_block в executor. Сравниваются прежние начало/конец из снимка; дополнительная проверка expected внутри SQLite-транзакции защищает от гонки. Ошибка/конфликт не меняют запись, предпросмотр откатывается; Escape отменяет жест. MouseArea.preventStealing предотвращает перехват жеста прокруткой. Дедлайн, задача-владелец и выполнение не меняются. Схема остаётся v3.

Проверки: 148 pytest passed, Ruff check/format и qmllint трёх QML — успешно. 9 новых проверок: сдвиг/размер, локальные дни и DST, ночные сегменты, точность, конкурентная версия, Qt-жесты и откат. Native xcb/Cinnamon: реальный QML-сценарий 1 passed; перенос по дням, сдвиг 30 мин, растягивание 15 мин, Escape, ошибка SQLite с откатом, точная форма, конфликт устаревшего снимка и новый процесс. Кадры осмотрены, локально artifacts/t12/ (Qt-клики, не приёмка пользователем).

Wheel собран offline, содержит Main.qml/CalendarPane.qml/DayTimeline.qml. Извлечённый пакет запущен из другой папки с подтверждением импорта оттуда, --smoke-test завершился с кодом 0. pysidedeploy.spec включает три QML; самостоятельная поставка остаётся T02. Все проверки во временных профилях, личная база не открывалась. Windows/Wayland не проверены.

Ветка codex/calendar-drag, коммит `feat: move and resize calendar blocks with mouse` (ID — Git). Следующий этап T13.

## T12a — самостоятельные события

Ветка `codex/calendar-events`, локальный коммит `feat: add standalone calendar events` (точный ID — в Git). Календарь → «+ В расписание» → «Событие»: название и интервал, даже если задач нет. Фиолетовые записи редактируются по клику, переносятся и растягиваются мышью. Пересечения проверяются со всеми записями; время задач, их прогресс и дедлайны не меняются. Корзина задач не скрывает самостоятельные события.

WorkBlock допускает task_id=None с обязательным названием. TaskStore использует схему v4: переход v1–v3 выполняется одной транзакцией, сохраняет ID/точные даты/архивные блоки. Ошибка миграции откатывает даже замену таблицы. Изменены domain/calendar.py, storage/sqlite.py, ui/calendar.py, ui/tasks.py, CalendarPane.qml и DayTimeline.qml; добавлены тесты событий и общий помощник жестов.

Проверки: 156 pytest passed; native GUI xcb/Cinnamon — 1 passed, кадры осмотрены и сохранены в artifacts/t12a/. Ruff check/format, qmllint трёх QML — успешно. Wheel собран offline, содержит три QML и запускается после извлечения из другой папки (код 0). Все профили временные. Standalone остаётся T02; Windows/Wayland не проверены. Следующий шаг остаётся T13, фокус-сессии.

## T13 — фокус-сессии

В карточке задачи «Начать фокус» запускает секундомер с пустым полем длительности или с планом в целых минутах. Активный таймер доступен над задачами и календарём. При достижении плана появляется предложение завершить или продолжить, отсчёт идёт до решения пользователя. При старте новой сессии нужно подтвердить завершение текущей. Карточка показывает отдельно ожидаемое, запланированное и затраченное в завершённых сессиях время.

domain/focus.py рассчитывает длительность и достижение плана. storage/sqlite.py добавляет схему v5 с сессиями и отдельными интервалами работы. ui/tasks.py выполняет записи в существующем фоновом потоке и обновляет отсчёт из снимка. Main.qml содержит управление и историю. Паузы не учитываются в длительности, история переживает перенос задачи в корзину.

159 pytest passed. Сценарий в X11 прошёл, осмотрены кадры таймера и истории. Ruff и qmllint прошли. Offline-сборку wheel остановило отсутствие Hatchling в кеше. Все проверки использовали временные профили. Для текущей версии запускать через uv. Пока незавершённый рабочий интервал остаётся открытым между запусками, поэтому перед выходом следует завершить или приостановить сессию. Windows и Wayland не проверялись.

Локальная фиксация `feat: add task focus sessions`, ID в Git. Следующий шаг T14.

## T14 — восстановление и история фокуса

При открытии профиля с незавершённой сессией Main.qml предлагает подтвердить время окончания. Счётчик ждёт решения пользователя. Можно завершить по последней сохранённой отметке, при этом сохраняются закрытые интервалы и исключается время после отметки. История задачи позволяет добавить интервал вручную и изменить длительность. Сокращение убирает работу с конца, увеличение продлевает последний интервал. Паузы между оставшимися интервалами сохраняются, а время через полночь показывается по местным дням.

Изменены domain/focus.py, storage/sqlite.py, ui/tasks.py и Main.qml. Используется прежняя схема v5. Запись и исправление атомарны, при исправлении проверяется ревизия. 163 теста прошли. Сценарий принудительного завершения, восстановления и правки проверен также в X11. Кадры осмотрены. Ruff и qmllint прошли. Профили временные. Обработка сна, блокировки и штатного выхода относится к T15. Отдельную поставку и другие платформы на этом этапе не проверяли.

Локальная фиксация `feat: recover and edit focus history`, ID в Git. Следующий шаг T15.

## T15 — сон, блокировка и выход

LinuxPowerMonitor в platform/power.py подписывается на PrepareForSleep logind и ActiveChanged Cinnamon через Qt D-Bus. Во время работы таймера запрашивает короткую отсрочку сна, чтобы успеть записать паузу. TaskController сохраняет время получения сигнала и обрабатывает событие после текущей команды, если база занята. Возобновление ручное. Main.qml при закрытии окна с текущей сессией предлагает остаться либо сохранить её и выйти. Терминальные сигналы завершают процесс с прежним поведением, открытая сессия доступна через восстановление T14.

164 теста прошли, Ruff и qmllint прошли. На Linux Mint / Cinnamon / X11 проверены тестовые сигналы на изолированной шине и подтверждение выхода. На настоящем logind проверены выдача и освобождение отсрочки. Реальный переход компьютера в сон и физическая блокировка рабочего стола не запускались. Другие рабочие столы, Wayland и Windows не проверялись. Схема v5 сохранена.

Локальная фиксация `feat: pause focus on sleep and screen lock`, ID в Git. Следующий шаг T16.

## T16 — недельная статистика

Во вкладке «Статистика» можно выбрать неделю с понедельника по воскресенье. Прогресс усредняется по главным задачам с дедлайном в этом интервале. Счётчик завершений берёт дату последнего перехода в завершённое состояние, а счётчик просроченных относится к текущему моменту. Сессии фокуса в завершённой истории распределяются по местным дням, включая переходы через полночь и границы недели. В разбивке по задачам оценка длительности показывается рядом с фактическим временем за неделю.

SQLite v6 добавляет даты завершения. Старые задачи без даты сохраняют свой прогресс и отмечены отдельно от недельного счётчика. Изменены domain/statistics.py, domain/task_list.py, storage/sqlite.py, ui/tasks.py, Main.qml, StatisticsPane.qml и список ресурсов сборки.

168 тестов, X11, Ruff и qmllint прошли. Все проверки с временными профилями, Windows и Wayland не проверялись. Offline-сборка wheel остановилась из-за отсутствия Hatchling в кеше. Запуск из исходников через uv доступен.

Локальная фиксация `feat: add weekly progress and statistics`, ID в Git. Следующий шаг T17.

## T17 — вложения

Главная задача открывает «Вложения», подзадача и пункт — «Файлы». Системный выбор файла запускает фоновое копирование. Открытие передаёт приложению по умолчанию сохранённую копию. Отображается исходное имя, совпадающие имена изолированы по UUID.

SQLite v7 добавляет attachments. Файлы хранятся в attachments внутри профиля, а путь восстанавливается по ID и безопасному расширению. Метаданные публикуются после копирования и проверки владельца. Ошибки записи удаляют незавершённую копию. При аварийном завершении между копированием и записью возможен файл без метаданных. В корзине файлы сохраняются, удалённые узлы скрыты, восстановление возвращает вложения. Окончательная очистка относится к T18.

172 теста, X11, Ruff и qmllint прошли. Временный внешний обработчик Linux прочитал копию после переноса оригинала через резервный путь открытия Qt. Отдельный запуск портала в изолированном сеансе не завершился успешно. Windows, Wayland и самостоятельная поставка не проверялись. Локальная фиксация `feat: add managed task attachments`, ID в Git. Следующий шаг T18.

## T17a — общие материалы

Вкладка «Материалы» хранит файлы без задачи. Вложения любого уровня могут прикреплять ссылки через «Из материалов». Материал открывается из обеих точек. Повторная ссылка того же владельца не дублируется. Корзина скрывает ссылки удалённых узлов и сохраняет материал. После восстановления ссылки снова видны.

SQLite v8 добавляет materials и material_links без переписывания записей вложений v7. Используются существующие фоновое копирование, каталог attachments и внешний обработчик файлов. Изменены storage/attachments.py, storage/sqlite.py, ui/tasks.py и Main.qml.

173 теста, сценарий X11, Ruff и qmllint прошли. X11 проверялся на временном профиле с обработчиком тестового файла. Windows, Wayland и самостоятельная поставка не проверялись. Локальная фиксация `feat: add shared materials library`, ID в Git. Следующий шаг T18.

## T18 — выборочная очистка корзины

Корзина показывает галочки выбора и список записей перед подтверждением. Отдельно архивированных потомков нужно выбрать вместе с родителем. Очистка ветки удаляет её вложения и ссылки. Очистка корня также удаляет связанные блоки, фокус-сессии, даты завершения и постоянный ID. При открытой сессии очистка корня требует сначала её завершить. Исходники, самостоятельные события, библиотека и другие записи корзины сохраняются.

SQLite v9 добавляет очередь удаления копий. Сначала фиксируется транзакция базы. Затем удаляются только подтверждённые управляемые копии. Если файл недоступен, очередь остаётся после перезапуска и показывается кнопка повтора. Изменены storage/sqlite.py, storage/attachments.py, ui/tasks.py и Main.qml.

178 тестов, сценарий X11, Ruff и qmllint прошли. Все проверки на временных профилях. Windows, Wayland и самостоятельная сборка не проверялись. Локальная фиксация `feat: add selective trash cleanup`, ID в Git. Следующий шаг T19.

## T19 — резервные копии

Кнопка «Копии» открывает ручное создание, выбор папки и восстановление. Ежедневная копия создаётся на первом запуске в локальный день. Ротация оставляет семь автоматических архивов этого профиля в выбранной папке. Ручные архивы сохраняются. В архив входят снимок базы SQLite и файлы, на которые ссылаются вложения или материалы, включая файлы корзины. Настройки и ключи из профиля не копируются.

Дата и подтверждение доступны после проверки архива. При восстановлении новые файлы публикуются под свежими внутренними UUID, затем SQLite атомарно заменяет рабочую базу. Старые копии удаляются через очередь T18 после переключения. Аварийный выход до переключения может оставить лишние файлы без ссылок, прежний профиль остаётся читаемым. QLockFile блокирует одновременный запуск двух экземпляров «Ритма» с одним профилем.

182 теста, X11, Ruff и qmllint прошли. Использованы временные профили. Проверены SQLite с WAL, связанное содержимое, подмена после предпросмотра, отказ записи, ротация двух профилей в одной папке и отмена восстановления. Схема v9 не менялась. Windows, Wayland и самостоятельная сборка не проверялись. Локальная фиксация `feat: add profile backups and restore`, ID в Git. Следующий шаг T20.

## T20 — условные темы и доступность

По уточнению пользователя подготовлены четыре темы с временными палитрами. «Космос» использует тёмную базу, «Джунгли» — светлую. Отдельно доступен системный режим. Appearance.qml объединяет цветовые роли и размеры. Основные панели и диалоги используют эти роли. Финальные изображения, композиция и стили тем добавляются после общего дизайна.

«Вид» сохраняет тему и масштаб в appearance.json. Изменения записываются атомарно в рабочем потоке. При ошибке записи прежняя настройка сохраняется. Контролы и текст масштабируются, в узком окне навигация переносится на следующие строки. Клавиатура поддерживает основные разделы, поиск, новую задачу, масштаб и диалог оформления. Модальные формы защищены от переключения разделов глобальными сочетаниями.

185 тестов прошли. Проверены сохранение всех вариантов, повторный запуск, отказ записи, клавиатура, базовые палитры и окно 640×480 при 150%. Дополнительно проверены календарные жесты после изменения размеров. Сценарий X11 пройден, кадры осмотрены. Ruff и qmllint прошли. Windows, Wayland и самостоятельная поставка не проверялись.

Локальная фиксация `feat: add provisional themes and interface preferences`, ID в Git. Следующий шаг T21.

## Корректировка подключения помощника — 13 ноября

По просьбе пользователя обновлены TASKS и согласованные пункты SPEC. Основной вариант T23 — официальный вход через ChatGPT и включённые лимиты подходящего аккаунта. Доступность проверяется перед интеграцией. Общие контракты предусмотрены в T22, окно агента и управление подключением — в T24. Необязательный T23a добавляет кандидатов Copilot, Anthropic/Claude и другие сервисы с проверкой официальных способов подключения.

Изменены только документы. Реализация помощника не начиналась. Проверены согласованность требований и diff. Локальная фиксация `docs: revise agent authentication and provider plan`, ID в Git. Следующий этап разработки остаётся T21.


## T21 — трей и запуск (13 ноября)

Готовы трей с открытием/выходом, скрытие крестиком без остановки фокуса, безопасный выход с подтверждением, объяснение отсутствия трея и возврат окна при его исчезновении. «Приложение» управляет опциональным Linux-автозапуском и скрытым стартом. По умолчанию автозапуск выключен. Отмена настроек не пишет файл; ошибка записи сохраняет предыдущее состояние. Компаньон остаётся T28–T29, ИИ не подключался.

Изменены app.py, Main.qml, новые platform/desktop.py и platform/autostart.py, тесты test_desktop.py/ui_desktop_scenario.py, pysidedeploy.spec и документация. Схема SQLite и данные пользователя не менялись. Пользовательские правки ISSUES.md, форматирования TASKS.md и assets/ не включаются в коммит.

Проверки T21: полный pytest — 189 passed; Ruff check/format и qmllint пяти файлов — успешно; отдельные проверки T21 — 4 passed. Осмотрены снимки обычного окна и настроек 640×480 при масштабе 150%. Реальная графическая сессия — Cinnamon/X11, временный профиль /tmp/ritm-t21-native-final; проверены доступный трей, команды меню, скрытие/возврат, сохранение фокуса и выход. Пропадание трея проверено подменой доступности, саму панель не перезапускали. Автозапуск создан/отключён во временном XDG-каталоге; GLib действительно запустил тестовый Desktop Entry. Выход из пользовательской сессии и повторный вход не выполнялись. Windows/Wayland и standalone T21 не проверены. Видимость компаньона подключается в T28.

Фиксация шага: локальный коммит `feat: add system tray and opt-in Linux autostart`, ветка codex/calendar-events (точный ID — в Git). Следующее действие — T22 с подменной сетью, по обновлённому плану входа через аккаунт.


## T22 — основа помощника (13 ноября)

Готовы общий контракт подключения и выбранной модели, MockAdapter без сети, строгий разбор ответов, просмотр и редактирование черновика, подтверждённое создание задачи и добавление новых подзадач к выбранной. Поля/пункты исходной задачи сохраняются. Перед применением сравнивается снимок; ручные изменения не затираются. Отмена и поздний ответ ничего не записывают. Веса и каскад выполнения используют существующую Python-логику.

SQLite v10 добавляет квитанции подтверждений без текста запроса/ответа. Повторное применение, перезапуск, два параллельных подтверждения и повтор после удаления не дублируют данные. Изменение дерева и квитанция атомарны. Резервные копии v9 поддерживаются и мигрируются во временной папке, новые копии сохраняют квитанции.

Файлы: integrations/assistant.py, application/drafts.py, ui/assistant.py, qml/AssistantDialog.qml; изменены TaskService, TaskStore, backup.py, Main.qml, app.py, pysidedeploy.spec. Добавлены test_assistant_drafts.py/ui_assistant_scenario.py, миграционные фикстуры прежних тестов приведены к старым схемам. Документация синхронизирована. Пользовательские ISSUES.md, форматирование TASKS.md и assets/ сохраняются отдельно.

Проверки: полный pytest — 216 passed (101,35 с); после добавления проверки отказа квитанции/миграции — весь набор T22, 28 passed. Ruff check/format и qmllint шести QML прошли. GUI-сценарий Cinnamon/X11 прошёл с временным профилем /tmp/ritm-t22-native; осмотрены обычный и узкий (640×480, 150%) предпросмотр. Дополнительная финальная проверка X11 — /tmp/ritm-t22-final-native. Проверены отсутствие записи до подтверждения, сохранение правок и полей, отмена, отзывчивость при задержке, прежний поздний ответ, устаревший снимок и ошибка адаптера без раскрытия его текста. Личная база и платные запросы не использовались.

Ограничения: шаблон не понимает запрос как нейросеть, аккаунты и настоящие модели не подключены. История чата — T24, анализ файлов — T26. Windows, Wayland и самостоятельная поставка T22 не проверены. Локальная фиксация `feat: add validated assistant drafts and mock provider`, ветка codex/calendar-events; точный ID — в Git. Следующее действие — T23, сначала официальная проверка возможности авторизации.


## T23 — подключение аккаунта (13 ноября, in_progress)

Реализованы browser OAuth/OIDC с PKCE, проверка RS256/issuer/audience/nonce, стабильные host/client ID, Secret Service/память с пояснением, refresh/logout, текущий каталог аккаунта, выбор модели, Responses/SSE и сообщения лимитов без другого биллинга. Панель подключения работает с черновиками T22. Проба требует отдельной галочки/кнопки и не содержит задач. При запуске нет сети или восстановления токенов. Секреты не поступают в QML/SQLite/архивы. Необязательный API-key режим пока не реализован, переключение нескольких аккаунтов — будущий интерфейс.

Файлы: integrations/chatgpt.py, platform/credentials.py, ui/connection.py, qml/ConnectionPane.qml, изменения app.py, ui/assistant.py и QML помощника, pyproject.toml/uv.lock, pysidedeploy.spec; новые test_chatgpt.py и ui_connection_scenario.py. Документация и инструкция CHATGPT_CONNECTION.md синхронизированы. Пользовательские ISSUES.md, форматирование TASKS.md и assets/ не включаются в коммит.

Проверки: полный pytest — 231 passed (109,46 с); финальный набор T23 с дополнительными случаями выбора модели/регистрации/повторного согласия — 18 проверок. Ruff check/format и qmllint семи QML прошли. X11/Cinnamon с подменными OpenAI, аккаунтом и keyring — passed, кадры обычного/узкого (640×480, 150%) окна осмотрены; /tmp/ritm-t23-native. Разрешённые loopback-сокеты потребовались для OAuth-тестов; в ограниченном режиме они запрещены. Зависимости установлены и зафиксированы: keyring 25.7.0, PyJWT 2.15.1, cryptography 50.0.2. Новых системных пакетов нет.

Реальный вход, допуск аккаунта/проекта, живой Secret Service с токенами и настоящий Responses-запрос НЕ проверялись. Реальные платные запросы не выполнялись, чужие credentials не читались. T23 не завершён по критерию живой проверки с согласия пользователя. Windows/Wayland и новая самостоятельная поставка не проверены. Локальная фиксация `feat: add ChatGPT account connection and subscription adapter`, ветка codex/calendar-events; точный ID — в Git. Следующее действие — проверка пользователем по CHATGPT_CONNECTION.md.


## T23 — диагностика ошибки «Нет связи» (13 ноября)

Уточнение пользователя: сообщение появляется сразу после Continue with ChatGPT, браузер не открывается. Прямая проверка публичного https://auth.openai.com/.well-known/openid-configuration из обычной сети компьютера (без токенов и inference) показала SSLEOFError, UNEXPECTED_EOF_WHILE_READING, до HTTP-ответа. Пользователь подтвердил, что адрес не открывается и в обычном браузере. Это сбой сетевого доступа; конкретная причина в маршруте/прокси/фильтрации не установлена. Настройки системы, маршрутизации и TLS не менялись.

В коде воспроизведён отдельный дефект: Transport терял причину URLError/OSError и показывал одинаковый текст. Регрессия сначала failed (DNS превращался в «Нет связи»), затем passed. ChatGPTError и Transport теперь различают DNS, TLS, проверку сертификата и таймаут; показывают статический этап и числовой HTTP-статус. URL с параметрами, сведения прокси и ответ сервера не выдаются пользователю. Это исправление диагностики, а не восстановление внешнего соединения.

Изменены integrations/chatgpt.py, test_chatgpt.py и ui_connection_scenario.py, инструкция подключения и документы передачи. Проверки: ChatGPT + черновики — 52 passed (14,68 с); GUI-сценарий X11 на подменном сервере проверяет ошибку до браузера и успешный повтор, снимок /tmp/ritm-t23-network-native. Ruff check/format и diff --check прошли. Полный набор не повторялся: изменение ограничено ошибками соединения. Платных/авторизованных запросов не было, личный профиль не читался.

T23 остаётся in_progress. Пользовательский вход и настоящий запрос всё ещё не проверены. Локальная фиксация `fix: explain ChatGPT network failures before browser sign-in` (точный ID — в Git). Следующее действие: добиться открытия публичного discovery-адреса из используемой сети, затем повторить вход и согласованный тест по инструкции. Пользовательские ISSUES.md, форматирование TASKS.md и assets/ сохранены отдельно.


## T26 — чтение выбранных файлов (13 ноября)

Пользователь подтвердил, что подключение работает, и попросил доступ помощника к прикреплённым файлам для составления подзадач. По этому указанию T26 выполнен раньше T24; его фактические зависимости T17a/T22. Сообщение пользователя фиксируется как пользовательская проверка подключения; самостоятельная проверка агентом реального аккаунта/запроса с файлами не выполнялась, T23 не закрывается по неподтверждённому критерию контрольного запроса.

Готовы выбор файлов из вложений всего выбранного дерева и библиотеки, отображение источника/имён до отправки, чтение TXT/MD/текстового PDF и передача только выбранных текстов в Request/ChatGPTAdapter. Содержимое рассматривается как данные; модель не получает путь/инструменты чтения диска. Подзадачи проходят существующий черновик/подтверждение. Поддержаны UTF-8, UTF-16 BOM, Windows-1251. Сканы/пароль/повреждение, пропажа копии, неподдерживаемый формат и лимиты объясняются до API-запроса. Ограничены 5 файлов, 8 МиБ каждый, 100 страниц PDF, суммарно 60 000 символов. Чтение отменяется отдельным процессом с таймаутом 25 с и ограничением памяти на Linux.

Файлы: application/file_context.py, integrations/file_text.py, SourceText/Request, ChatGPTAdapter и его инструкция, AssistantController/AssistantDialog, служебный CLI app.py; pypdf 7.0.1 в pyproject/uv.lock. Добавлены test_file_context.py и ui_file_context_scenario.py, прежние GUI-сценарии ожидают готовности нового асинхронного каталога. Новых данных в SQLite или кеша текста нет. Пользовательские ISSUES.md, форматирование TASKS.md и assets/ сохранены отдельно.

Проверки T26: полный pytest — 252 passed (114,30 с); отдельный набор T26 — 11 passed; Ruff check/format, qmllint семи QML и diff --check — успешно. На Cinnamon/X11 прошёл отдельный сценарий выбора PDF, передачи его текста тестовому адаптеру и подтверждённых подзадач, проверки отсутствия чтения невыбранного материала/чужого вложения и ошибки пропавшей копии. Осмотрены файлы в /tmp/ritm-t26-native: assistant-files.png, assistant-file-draft.png, assistant-files-narrow.png (640×480, 150%). Личная база/файлы/учётные данные не читались, настоящих API-запросов не выполнялось. OCR/DOCX, Windows/Wayland и Nuitka-ветка чтения не проверены. Локальная фиксация `feat: let assistant read explicitly selected task materials`, точный ID — в Git. Следующее действие — пользовательская проверка чтения своего файла; затем T24 с уточнённым результатом T23.


## T24 — чат и локальная история (13 ноября)

Готовы уточнение проверенного предложения в текущем обсуждении, отображение запросов/ответов/статусов, новый диалог, локальное сохранение и отключение будущих записей, очистка с подтверждением, продолжение после перезапуска по явному выбору. Контекст отделяется по режиму/задаче/провайдеру/модели. История сама по себе не передаётся после запуска и не применяет старые предложения. До четырёх последних обменов и 120000 символов в рабочем контексте. Вложения остаются явно выбранными, исходные тексты и токены не записываются в историю.

Новый storage/chat_history.py, ChatTurn/Request.history, дополнения AssistantController, AssistantDialog/ConnectionPane, сброс контекста в ConnectionController. chat-history.json отдельно от SQLite/копий, атомарная запись вне UI, 0600; ограничение 1 МиБ/1000 записей не удаляет прежнее. Прежние записи при отключении сохраняются, новые только в памяти; повторное включение не сохраняет их задним числом. Повреждённая история не затирается автоматически. Эпоха/ID предотвращают возвращение очищенных сообщений после запоздалого ответа.

Проверки: полный pytest — 257 passed (125,50 с). Затем добавлена проверка отключения у границы размера; финальный набор T24 — 6 passed (8,81 с). GUI прошёл в трёх процессах (сохранение/перезапуск/проверка очистки), включая продолжение, ручную правку в контексте, смену модели и очистку при активном запросе. Отказ записи проверен отдельно в Python. X11/Cinnamon — passed: /tmp/ritm-t24-final-layout, осмотрены chat-history.png и chat-narrow.png, проверены 640×480/150% и перенос длинных подписей. Ruff check/format, qmllint семи QML и diff — успешно.

Документы SPEC/ARCHITECTURE/DEVELOPMENT/TESTING/TASKS и инструкция подключения обновлены. Пользовательские ISSUES.md, форматирование TASKS.md и assets/ не включаются. Все данные тестовые, настоящих запросов или чтения личной истории не было. Одна активная регистрация аккаунта остаётся ограничением T23; его реальная контрольная проба не подтверждена агентом. Windows/Wayland и standalone не проверены. Локальная фиксация `feat: add assistant chat history and explicit conversation resume` (точный ID — в Git). Следующее действие — T25; T23a с другими провайдерами остаётся необязательным.


## T25 — рабочие часы и предложения расписания (14 ноября)

Готовы рабочие интервалы по дням недели (working-hours.json), окно из календаря, выбранная задача/период/пожелания, контекст свободного времени без названий чужих задач, проверка предложенных блоков, редактирование и подтверждение. Настройки сохраняются отдельно от базы/копий, повреждение требует явного пересохранения. Остаток — ожидаемая длительность минус сумма уже запланированных блоков задачи во всём календаре, не меньше нуля. Новые блоки только в рабочих часах, будущем, до срока, без пересечений; текущий момент округляется вверх до четверти часа. Пустое свободное время/нулевой остаток показываются без вызова API. Дедлайн, выполнение и прежние записи не изменяются.

Весь набор сохраняется атомарно с квитанцией в существующей схеме v10; ошибка записи не оставляет частичных блоков или квитанции. Повторное подтверждение возвращает прежний результат. Изменения задачи, занятости, суммы плановых блоков и часов отклоняют устаревший черновик. Отмена/закрытие игнорируют поздний ответ; во время сохранения закрытие запрещено. При нехватке времени можно подтвердить посильную часть; смена задачи/периода/пожеланий сбрасывает прежнее предложение. Черновик/пожелания расписания в чат/на диск не записываются.

Файлы: application/planning.py, storage/working_hours.py, ui/planning.py, PlanningDialog.qml, интеграция app/Main/CalendarPane, Request/MockAdapter/ChatGPTAdapter и атомарная операция TaskStore. Тесты test_planning.py/ui_planning_scenario.py. SPEC/ARCHITECTURE/DEVELOPMENT/TESTING/TASKS обновлены. Чужие ISSUES.md, форматирование TASKS.md и assets/ сохраняются вне коммита.

Проверки: полный набор — 278 passed (139,19 с), до последних уточнений округления/пустого контекста/правок формы. Окончательный T25 — 24 passed (9,68 с) на Cinnamon/X11, включая два процесса/перезапуск, действительный ввод в QML, частичную оценку, отказ изменившихся часов, отмену запоздалого ответа, исправление повреждённых настроек, точную длительность DST, откат транзакции и повтор после перезапуска. Дополнительно прежние адаптер/черновики/запуск — 54 passed (17,78 с). Осмотрены schedule-draft.png и schedule-narrow.png в /tmp/ritm-t25-final (640×480, 150%). Ruff check/format, qmllint восьми QML и diff --check прошли. Windows/Wayland, standalone и настоящее планирование ChatGPT не проверены; пользовательский профиль и токены не читались.

Локальная фиксация `feat: add working hours and confirmed schedule proposals` (точный ID — в Git). Следующее действие — T27: пользовательские текстовые навыки с прежними ограничениями контекста и подтверждений. T23 остаётся с отдельной реальной пробой; T23a необязателен, финальные темы и компаньон ждут будущего дизайна/ассетов.


## T27 — текстовые навыки (15 ноября)

Готовы создание, редактирование, повторное сохранение без дубликата и явный выбор одного навыка/«Без навыка» для создания, разбиения и расписания. Domain Skill содержит UUID/name/description/instruction; обязательны название и инструкция. Ограничены поля 120/1000/12000 символов, 100 записей/1 МиБ. Skills.json создаётся при первом сохранении, атомарен, 0600, отдельно от базы/истории/копий задач. Ошибки записи, повреждение и устаревшая правка сохраняют прежний файл и текст редактора. Сохранение не включает навык автоматически, после перезапуска выбор пустой.

SkillPane в чате и планировании показывает выбранное название/описание и редактор полной инструкции. Только выбранный immutable snapshot попадает в Request.skill как пользовательские пожелания, не как developer instructions; новых инструментов, файлов или прав нет. Обычные валидаторы/черновики/подтверждение сохраняются. Смена/отключение/правка выбранного навыка отменяют черновик/контекст, отпечаток версии отделяет scope истории. Старые диалоги без навыка совместимы; продолжение с навыком требует прежней версии. Инструкция отдельно в сообщения не дублируется, в label видно название. MockAdapter остаётся фиксированным шаблоном.

Файлы: domain/skills.py, storage/skills.py, ui/skills.py, SkillPane.qml; дополнены Request/ChatGPTAdapter, AssistantController/PlanningController, AssistantDialog/PlanningDialog. При проверке масштаба ограничена ширина и добавлен отступ footer помощника, чтобы кнопки оставались внутри окна. Добавлены test_skills.py/ui_skills_scenario.py. SPEC/ARCHITECTURE/DEVELOPMENT/TESTING/TASKS обновлены. Новых зависимостей и миграций нет. Пользовательские ISSUES.md, форматирование TASKS.md и assets/ вне коммита.

Проверки: полный pytest — 303 passed (144,09 с); начальная регрессия истории/черновиков/планирования — 58 passed (23,78 с). Набор T27 — 21 passed (8,88 с) на Cinnamon/X11, затем финальный GUI после правки ширины footer — passed (9,59 с). Проверены атомарность/отказ/лимиты/повреждение, сохранение после перезапуска, отсутствие автоматического выбора/запроса, создание и разбиение только после подтверждения, выбранный навык в планировании, отсутствие файлов без выбора, отказ избыточных полей, несовпадение версии при продолжении, блокировка выбора при запросе и игнорирование позднего ответа. Осмотрены skills/skills-narrow/skills-editor-narrow.png в /tmp/ritm-t27-final/test_skill_gui_and_restart0 (640×480/150%). Ruff check/format, qmllint девяти QML и diff --check прошли. Настоящая сеть, личные библиотеки и учётные данные не использовались; Windows/Wayland/standalone не проверены.

Локальная фиксация `feat: add reusable text skills for assistant requests` (точный ID — в Git). Следующее действие — T28: сверить пользовательские ассеты/пожелания к вариантам компаньона, затем реализовать ограниченный этап окна/положения/меню и фокусировки по S12. Финальный дизайн пользователя пока не считать утверждённым. T23 остаётся с отдельной реальной контрольной пробой, T23a необязателен.


## T28 — три временных компаньона (15 ноября)

Пользователь уточнил три вида: китайский дракончик, котёнок, щенок. Осмотрены assets/pets/dragon.jpg/cat.jpg/dog.jpg, оригиналы сохранены без редактирования. Реализовано отдельное окно Qt Quick с выбором вида/четырёх размеров, перетаскиванием и маской кликов. Белый фон JPG остаётся, прозрачные поля вокруг изображения пропускают ввод. По умолчанию компаньон выключен, включение через новую кнопку главного окна. Выбор/размер/положение сохраняются в companion.json отдельно от задач и копий; при изменении доступных экранов координаты ограничиваются видимой областью.

Контекстное меню открывает Ритм, запускает существующий секундомер выбранной задачи либо паузу/продолжение активного фокуса; восстановление сессии открывается в главном окне и не выполняется автоматически. Есть выбор персонажа/размера, будущая настройка muted, скрытие на 5 минут с досрочным возвратом и полное выключение. Закрытие окна выключает только персонажа и не перезапускает его; выход приложения закрывает окно/таймеры/worker. При завершении процесса отложенная запись положения сбрасывается. Анимации/реплики/fullscreen остаются T29; настоящие ассеты будут добавлены позже по указанию пользователя.

Файлы: storage/companion.py, platform/companion.py, CompanionWindow.qml, app/Main, test_companion.py/ui_companion_scenario.py, pyproject force-include. Картинки включены непосредственно из исходного assets/pets в wheel, побайтно сравнены с оригиналами. Прочие пользовательские assets/theme_*, ISSUES.md и форматирование TASKS.md не включаются в этот коммит. Новых зависимостей/миграций нет; после обновления editable-пакета сохранён прежний набор упаковочных зависимостей.

Проверки: полный pytest — 312 passed (150,23 с); отдельный набор — 9 passed на Cinnamon/X11 (7,62 с); финальный X11 GUI при 640×480/150% — passed (8,20 с). XTest с учётом DPR проверяет клики под прозрачным полем и перехват на картинке; проверены перенос, выбор/размер, обычный фокус, временный возврат, Close без воскресения, перезапуск профиля и завершение настоящего entrypoint одним SIGINT. Коррекция отключённого монитора проверена unit-прямоугольниками, реальная смена нескольких мониторов не выполнялась. Осмотрены три pet-window.png и настройки в /tmp/ritm-t28-native-final и /tmp/ritm-t28-layout-final. Wheel построен offline в /tmp/ritm-t28-wheel; проверены три изображения и QML. Ruff check/format, qmllint десяти QML и diff --check прошли. Личные профили/ИИ не использовались. Windows/Wayland/новая standalone-поставка ещё не проверены.

Локальная фиксация `feat: add selectable static desktop companions` (точный ID — в Git). Следующее действие — T29 с логическими состояниями/репликами/настройками/fullscreen на текущих изображениях. Финальные анимации и общий дизайн ожидают пользователя. T23 по-прежнему имеет отдельную незаписанную реальную контрольную пробу, T23a необязателен.


## T29 — состояния, реплики и fullscreen (15 ноября)

По согласованию пользователя состояния работают на прежних JPG, без искусственного оживления и без готовых анимаций. domain/companion.Reactions предоставляет idle/working/paused/happy, локальные фразы начала/завершения/перерыва, expiry 8 с и общий cooldown 300/120/30 с. Перерыв 5–240 мин считается по elapsed существующего фокуса после начала/продолжения; пауза/сон/блокировка исключены и сбрасывают интервал после возобновления. Никаких автоматических пауз или сетевых запросов. Mute оставляет состояния, скрытые/подавленные события не накапливаются. Радость 8 с возникает только от успешного нового завершения главной задачи (включая последнего потомка), refresh/запуск/restore её не вызывают.

Под картинкой постоянная подпись; высота окна/маска/коррекция положения учитывают её. Источник Image отделён от бизнес-логики, окно показывается после Image.Ready; снимки тестов ожидают готовность рендера и проверяют пиксели статичной картинки при смене подписи. При визуальной проверке встроенный просмотрщик ошибочно показывал неполные снимки, однако исходные PNG проверены Qt/Pillow и содержат картинку; принудительный reload и пробный отдельный слой не вошли в приложение.

FullscreenMonitor — неблокирующий QProcess/xprop для активного X11-окна, период 1 с, таймаут 700 мс на шаг. Отказ держит последнее известное состояние, показывает статическую ошибку и повторяется автоматически; сырой stdout/stderr не попадает в UI. Неизменный результат не переставляет окно во время drag. Ручное скрытие/выключение не отменяются выходом из fullscreen, отключение/закрытие останавливают процессы и таймеры. Неподдерживаемая платформа или отсутствие xprop отражаются явно. Фактические анимации не добавлены, reduce_motion сохранён для будущих материалов.

Новые файлы domain/companion.py, platform/fullscreen.py, test_companion_reactions.py/ui_reactions_scenario.py/ui_fullscreen_probe.py; изменены прежние CompanionController, настройки, QML и сигнал taskCompleted. Расширенный companion.json читает старый набор без перезаписи; частота/перерыв/mute/reduce_motion/hide_fullscreen сохраняются явным применением. Миграций SQLite и новых зависимостей нет. Чужие ISSUES.md (включая его EOF-форматирование), форматирование TASKS.md и assets/theme_* вне коммита.

Проверки: исходный общий набор — 327 passed (155,74 с); окончательный общий — 328 passed (159,48 с). Финальный набор T29 на Cinnamon/X11 — 16 passed (11,15 с), включая настоящее fullscreen-окно, приоритет скрытия/выключения и сохранение настроек во втором процессе. Подменный xprop проверяет ошибку/таймаут, живой цикл событий и завершение процесса. Время управляется тестовыми часами без ожидания минут. Осмотрены подписи и настройки 640×480/150%; PNG/пиксели pet-break/pet-happy проверены в /tmp/ritm-t29-complete/test_reactions_gui_and_fullscr0. Ruff check/format, qmllint десяти QML, diff собственного patch прошли. Отладочные сценарии и отдельный слой убраны. Личные данные/реальный ИИ не использовались. Windows/Wayland и новая standalone-поставка не проверены; fullscreen адаптер пока только X11.

Локальная фиксация `feat: add offline companion reactions and fullscreen hiding` (точный ID — в Git). Следующее действие — T30: полный выпускной Linux build и чистый runtime, включая ресурсы трёх персонажей, xprop/fallback и режим compiled чтения PDF. T23 остаётся с отдельной реальной контрольной пробой; дизайн/анимации будут подключены после предоставления пользователем.


## T33 — текущие I34/I35 (15 ноября)

Пользователь отложил T30/T31/T32 до готовности приложения и поручил T33. Текущий ISSUES содержит два пункта I34/I35, они закрыты; актуальный пользовательский список вошёл в фиксацию как требования этапа. Ранее удалённые пользователем пункты не восстанавливались. Этапы выпуска не выполнялись, T30–T32 остаются todo с отметкой отсрочки и изменённой по разрешению пользователя зависимостью T33.

I34: причина — calendarTasks включал все _rows без completed-фильтра. Новые блоки теперь предлагают только активные задачи. Выбор хранит UUID, завершение выбранной задачи при открытой форме переводит ComboBox в -1, а не подставляет другую активную. Существующий блок выполненной задачи сохраняет владельца и редактируется; локальный список редактора может содержать только этого прежнего выполненного владельца. Независимые события доступны и без задач. Кнопка «+ Блок» у выполненной задачи отключена. GUI-регрессия сначала failed на исходном списке, затем passed.

I35: DateTimeField.qml наследует TextField, сохраняет text/objectName/ручной ввод и добавляет modal picker: день/месяц/год, часы/минуты со стрелками/колесом, принятие/отмена/сегодня и очистка необязательного срока. До принятия текст не меняется; при выборе испускается textEdited, поэтому dirty/проверка предложений и сохранение часов не обходятся. Поддержаны прежний местный формат, ISO-период, время без даты, 24:00 окончания и явное смещение только в поддерживающих полях. Новых форматов базы/миграций/зависимостей нет.

Компонент подключён к обычному/ИИ-дедлайну, блокам/событиям, ручным датам фокуса, периоду/блокам планировщика и рабочим часам. Длительности остаются длительностями. Календарь учитывает високосность, границу года и годы 1–99 через setFullYear, год показан без разделителей тысяч. Popup использует тему/масштаб и прокрутку; финальный дизайн не менялся. Изменены CalendarPane/Main/AssistantDialog/PlanningDialog и календарный список TaskController; добавлены test_ui_fixes.py/ui_fixes_scenario.py/ui_picker_scenario.py. SPEC/ARCHITECTURE/DEVELOPMENT/TESTING/TASKS/ISSUES обновлены; assets/theme_* не затронуты. Форматирование таблиц TASKS от пользователя не включается в фиксацию.

Проверки: ранние I34 + прежний календарь — 6 passed; I34 + прежний список/формы — 16 passed; новые I34/I35 — 2 passed offscreen. Полный pytest — 330 passed (175,21 с). После уточнения кейса другой активной задачи и компактности/формата года финальный X11 — 2 passed (10,99 с). Проверены колесо часов/клавиша минут, 29.02.2028, переход 2028→2029, отмена неверного ввода, очистка дедлайна, сохранённый UTC с +03:00, ISO-дата/dirty и 24:00. Осмотрены нормальный/640×480/150% виды в /tmp/ritm-t33-final/test_date_time_picker_and_pers0. Ruff check/format, qmllint одиннадцати QML и diff --check прошли. Личные данные/ИИ не использовались; Windows/Wayland/упаковка не проверялись этой задачей.

Локальная фиксация `fix: filter completed calendar tasks and add date time pickers` (точный ID — в Git). Следующее действие — пользовательская проверка исправлений, затем новый ограниченный пункт из пополненного ISSUES либо согласованные работы над дизайном/ассетами. T30–T32 автоматически не возобновлять. T23 всё ещё имеет отдельно незафиксированную реальную контрольную пробу; финальные темы/анимации ожидают пользователя.

## План расширений — 16 ноября

Обновлены docs/SPEC.md (S16 и согласование прежних отложенных пунктов), docs/TASKS.md (T34–T42) и docs/STATUS.md. Записаны ответы пользователя, без изменения кода или текущего поведения. До T39 уточнить численные правила наград; до T41 — защиту облачных данных и детали протокола. Проверка этого шага — согласованность документов и diff --check; тесты приложения не запускались, так как код не менялся. Собственный шаг сохраняется коммитом `docs: record agreed extension roadmap` (точный ID — git log). Пользовательское форматирование TASKS и assets/theme_* не включать в коммит.

## T34 — Pomodoro, результат 16 ноября

Готовы domain/pomodoro.py, SQLite v11 с атомарной связью фокуса и цикла, UI tasks.py/PomodoroPane.qml/Main.qml, реплики компаньона и совместимость копий v9/v10/v11. Добавлены test_pomodoro.py/ui_pomodoro_scenario.py; заготовки старых миграций в test_assistant_drafts/test_attachments/test_trash_cleanup/test_weekly_statistics дополнены удалением новой таблицы перед понижением версии. Документы SPEC/TASKS/ARCHITECTURE/DEVELOPMENT/TESTING обновлены. Чужое форматирование TASKS и assets/theme_* сохранены вне собственного коммита.

Финальный полный pytest — 344 passed (189,86 с). Отдельный финальный T34 на Cinnamon/X11 — 14 passed (9,18 с); ранний совместный X11-набор Pomodoro/фокус/реакции — 37 passed (35,05 с). Ruff check/format (122 Python-файла), qmllint двенадцати QML и diff --check passed. Осмотрены pomodoro-overtime.png, pomodoro-narrow.png, pomodoro-settings-narrow.png в /tmp/ritm-t34-visual/test_pomodoro_gui_and_restart0. Это программные GUI-проверки и осмотр кадров, не пользовательская приёмка.

Исправлены найденные на проверках binding loop окна подтверждения и ограничение ширины панели при переключении компактного вида; финальный GUI проверяет ширину и доступность управления. Миграционные заготовки уточнены, реальная миграция v10, откат транзакции при отказе записи, повреждённый снимок и backup отдельно проверены. Все данные временные, реальные ИИ-запросы/аккаунты не используются. Windows/Wayland, физический сон и новая standalone-сборка не проверены. После аварии остаток перерыва берётся с последнего успешного checkpoint (обычно 5 с, при занятом/недоступном хранилище реже); рабочая сессия проверяется пользователем по S06.

Законченный шаг сохраняется локальным коммитом `feat: add persistent Pomodoro cycles`; точный ID — последний git log. Следующее действие — пользовательская проверка Pomodoro и затем согласованный переход к T35.

## T34a — настройка сна, результат 16 ноября

По указанию пользователя изменено правило S06/S16: автопауза сна/блокировки по умолчанию выключена, включая прежние профили. Добавлен storage/focus_settings.py; обновлены ui/tasks.py/platform/power.py/Main.qml. Переключатель и отдельное применение доступны в «Приложение». Настройка сохраняется в focus-settings.json внутри профиля, отдельно от резервных копий задач; чтение повреждения не перезаписывает файл, отказ записи сохраняет прежнее значение. Ручная пауза не снимается, следующий этап Pomodoro не начинается автоматически. Завершение приложения и аварийное восстановление не изменены.

Новые проверки — test_focus_settings.py/ui_focus_settings_scenario.py; прежние ui_power/ui_pomodoro явно включают автопаузу. Документы SPEC/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING обновлены. Итоговый полный pytest — 352 passed (196,97 с). Целевой X11-набор settings/focus/Pomodoro — 30 passed (32,12 с), финальная проверка кнопки сохранения на 640×480/150% — passed (8,17 с). Ruff check/format (125 файлов), qmllint двенадцати QML и diff --check passed. Осмотрены focus-settings-narrow.png/focus-settings-actions-narrow.png в /tmp/ritm-sleep-policy-visual/test_sleep_policy_gui_and_rest0.

Проверены False/True, новый процесс, работа/перерыв, длительная имитация сна, отсутствие автопереходов/автовозобновления и сохранность настройки при ошибке. Физический сон/блокировка не запускались; Windows/Wayland и новая самостоятельная сборка не проверены. Сеть/настоящий ИИ/личные данные не использовались. Собственный шаг сохраняется локальным коммитом `feat: make sleep and lock timer pause optional` (точный ID — git log); чужое форматирование TASKS и assets/theme_* остаются вне коммита. Следующий этап T35, не начат.

## T35 — файлы и изображения, результат 16 ноября

Добавлены application/media.py, ui/media.py, QML MediaDialog.qml; расширены contracts Request.files/Connection.input_kinds и ChatGPTAdapter, каталог/цикл AssistantController/AssistantDialog. Import сохраняет материал отдельно от разговора; редактор создаёт отдельную PNG-копию, оригинал не трогает. Бинарные входы разрешены точным проверенным GPT-6.1 Sol/GPT-6 Astra, остальные подключения сохраняют текстовый T26. До 5 файлов, 8 МиБ каждый/20 МиБ сумма, неподвижные PNG/JPEG/WebP до 12 млн пикселей и перечисленные документы. Права чтения ограничены выбранной задачей/потомками/материалами, локальные пути не отправляются.

Набор material_ids сохраняется с проверенным предложением; TaskService/TaskStore.apply_proposal связывают материалы, дерево и квитанцию одной транзакцией. Digest учитывает набор ссылок, старые пустые наборы совместимы. Повторное подтверждение не дублирует, пропавший материал/отказ ссылки откатывает задачу. Новых зависимостей/миграций нет, SQLite v11. T36 не начинался.

Финальный полный pytest — 360 passed (212,88 с), журнал /tmp/ritm-t35-suite.log. Совместный T35/T26/черновики на Cinnamon/X11 — 47 passed (31,00 с). Финальный GUI с прокруткой файлов/обрезки на 640×480/150% — passed (11,49 с). Осмотрены media-preview.png/media-preview-narrow.png в /tmp/ritm-t35-native/test_image_import_preview_rese0 и media-files-narrow.png/media-crop-narrow.png в /tmp/ritm-t35-visual/test_image_import_preview_rese0. Ruff check/format (130 Python-файлов), qmllint тринадцати QML и diff --check passed. Первые GUI-прогоны уточнили преобразование QJSValue в тесте и ожидание переразметки Flow при resize; новых неустранённых ошибок нет.

Проверены исходные bytes в inline input_image/input_file через подменный HTTP/подписку, отсутствие Files API, неподдерживаемая модель до сети, отмена/лимиты/чужие вложения, пиксели/обрезка/неизменность оригинала, настоящий Qt file picker, отказ/согласие повторной передачи, запрос без файлов после прежней отправки и отсутствие base64/preview URL в истории. Реальных ИИ-запросов, платного API и отправки пользовательских файлов не было. Реальная поддержка аккаунтом требует пользовательской пробы; неизвестным моделям бинарный ввод не приписывается. Windows/Wayland и новая standalone-сборка не проверены.

Обновлены SPEC/TASKS/ARCHITECTURE/DEVELOPMENT/TESTING и MEDIA_INPUTS.md с официальными источниками. Шаг сохраняется коммитом `feat: send selected files and images to assistant` (точный ID — git log). Чужие правки форматирования TASKS и assets/theme_* не включать в коммит. Следующий этап — T36 после указания пользователя.

## T36 — активные задачи и подтверждаемые правки, результат 16 ноября

Добавлен application/task_updates.py: публичная проекция всего активного списка (до 500 задач/5000 вложенных пунктов/256 000 байт), строгий ответ без записи либо patch одной задачи из снимка. Расширены Draft.operation, Request.tasks/current_time, Mock/ChatGPTAdapter, AssistantController и QML AssistantDialog. Переименование вынесено из TaskService в общий чистый completion.rename_node. Текущее время внедряется для относительных дат. Корзина/завершённые корни, файлы, категории, календарь и фокус автоматически не передаются; прежние режимы сохраняют свой контекст.

Preview показывает старые/новые значения, редактор позволяет проверить метаданные и существующие пункты/новые ветки/веса. Answer остаётся сообщением, не черновиком. Повторный разбор TaskService и обычная транзакция apply_proposal проверяют полную исходную задачу, сохраняют UUID и другие задачи, связывают выбранные материалы/квитанцию атомарно. Отмена/поздний ответ не пишут. История имеет scope update и явное продолжение после перезапуска; свежий снимок не сохраняется служебным полем истории. Удаление/перемещение и пакетные правки не включены. Новых зависимостей/настроек/миграций нет, SQLite v11.

Финальный полный pytest — 380 passed (235,93 с), /tmp/ritm-t36-suite.log. Совместный T36/черновики/история на Cinnamon/X11 — 54 passed (30,67 с), финальный GUI с прокруткой к diff — passed (10,67 с). Ruff check/format (134 Python-файла), qmllint тринадцати QML и diff --check passed. Осмотрены task-update-preview.png/task-update-narrow.png в /tmp/ritm-t36-visual/test_find_edit_and_stale_updat0 и task-update-editor-narrow.png в /tmp/ritm-t36-native/test_find_edit_and_stale_updat0. Первый GUI-прогон выявил прежний create-scope кнопки продолжения истории для нового режима; исправлен на update, перезапуск проходит.

Проверены фильтрация/пределы снимка, чужие/повторные ID/поля, каскад выполнения/конфликт отметок предка и потомка, новые ветки/веса, ответ без записи, чистый пользовательский контекст у адаптера без невыбранных файлов, устаревшее предложение и свежая генерация с сохранением чужой параллельной правки, повторная транзакция после открытия БД, отменённый поздний ответ, продолжение истории без автоматического запроса. Все профили синтетические, настоящая модель/личные данные не использовались. Реальная доступность/качество ответа аккаунта, Windows/Wayland и standalone отдельно не проверены.

Обновлены SPEC/TASKS/ARCHITECTURE/DEVELOPMENT/TESTING и TASK_UPDATES.md. Законченный шаг сохраняется локальным коммитом `feat: find active tasks and propose confirmed updates` (точный ID — git log). Чужое форматирование TASKS и assets/theme_* не включать. Следующий этап T37 после указания пользователя.


## T37a — исследование и модуль чтения Gmail, 16 ноября

Добавлены integrations/gmail.py, tests/test_gmail.py, GMAIL.md; обновлены SPEC/TASKS/ARCHITECTURE/DEVELOPMENT/TESTING/STATUS. GmailReader принимает токен/фильтр/отмену, читает профиль, все страницы UNREAD и тела писем через разрешённые GET. По умолчанию охват включает спам/корзину Gmail; отдельный флаг и q позволяют сузить его. MIME plain/HTML, без внешних загрузок и вложений; ограничения размера/сложности/времени, безопасные ошибки, отказ от неполного результата. Исчезнувшие/уже прочитанные/исключённые записи учитываются отдельно. Ключ аккаунт+ID и fingerprint содержания подготовлены для T37c, сами запись от дубликатов ещё не защищают.

Проверены официальные OAuth Desktop/PKCE/loopback, минимальный restricted scope gmail.readonly, требования регистрации/верификации и семидневные тестовые refresh tokens. Источники/фактические пределы в GMAIL.md. Регистрация Google Cloud, вход, настройка источника в помощнике и применение предложений не реализованы. При импорте/старте приложения нет сети. Новых зависимостей, профилей/миграций, пользовательских данных и изменений QML нет; SQLite v11.

Проверки: отдельный Gmail-набор — 43 passed (0,73 с). Совместный Gmail/черновики/правки задач/запуск — 93 passed (23,06 с), /tmp/ritm-t37a-check.log. Ruff check и format --check — passed (137 файлов), diff --check — passed. Полный pytest, native X11/осмотр UI, реальный вход/почта/LLM, Windows/Wayland и упаковка в этом шаге не запускались. Существующие GUI-сценарии в совместном наборе выполнялись offscreen. Все сервисы подменные, письма/токены синтетические.

Законченный шаг сохраняется локальным коммитом `feat: add read-only Gmail reader foundation` (ID — git log). Чужое форматирование TASKS и assets/theme_* остаются вне коммита. T37 остаётся in_progress. Точное следующее действие — T37b по границам выше; контекст продолжения — GMAIL.md.


## T37b — отдельное подключение и просмотр Gmail, 16 ноября

Добавлены integrations/google_auth.py, platform/gmail_credentials.py, ui/gmail.py, GmailPane.qml, tests/test_google_auth.py/ui_gmail_scenario.py; обновлены AssistantController/AssistantDialog, .gitignore и документы. Отдельное окно «Источники — Gmail»: реальный Qt picker конфигурации Desktop, вход через Google, явное локальное восстановление без сети, удаление подключения, q/спам-корзина, одноразовое согласие на ручное чтение, список/текст. Заголовки и тело plain text; закрытие/отмена/смена фильтра очищают просмотр, поздний результат не возвращается. Письма не добавлены в Request/чат/SQLite; T37c не начат.

OAuth использует фиксированные адреса Google, PKCE S256/state, одноразовый loopback 127.0.0.1, минимальный scope gmail.readonly и getProfile для адреса. Конфигурация/токены только отдельный защищённый сервис ProjectRitm.Gmail либо память с предупреждением. Отказ сохранения может оставить прежний защищённый вход, об этом предупреждение; отказ удаления не выдаётся за успех. Никаких новых файлов профиля, зависимостей/миграций, SQLite v11. Refresh только при явном чтении, 400/401 требует повторного входа. Нет автоматической сети при запуске. Приняты обычные старые адреса из официального JSON, но фактические запросы к современным фиксированным endpoint. Регистрация Google Cloud/настоящий вход/почта/LLM не выполнялись.

Проверки: полный pytest — 440 passed (234,43 с), /tmp/ritm-t37b-suite.log. После уточнения обычного формата конфигурации Google финальный Gmail-набор на X11 — 60 passed (8,39 с), /tmp/ritm-t37b-final.log; дополнительный чистый OAuth-набор — 15 passed (0,22 с). Отдельный GUI с проверкой положения footer — 1 passed (7,59 с). Прогоны не суммировать как уникальные тесты. Финальные Ruff check/format (142 файла), qmllint 14 QML и diff --check — passed. Осмотрены gmail-preview.png/gmail-narrow.png в /tmp/ritm-t37b-native/test_gmail_source_gui0 и gmail-body-narrow.png в /tmp/ritm-t37b-geometry/test_gmail_source_gui0. Светлая/тёмная тема, 640×480/150%, программные клики на настоящем Cinnamon/X11 с синтетическими письмами/подменным Google и локальным callback. Windows/Wayland/standalone и пользовательская приёмка отдельно не проверены.

Законченный шаг сохраняется локальным коммитом `feat: connect Gmail source and preview unread mail` (ID — git log). Собственные файлы и статус T37b включены; чужое форматирование TASKS и assets/theme_* исключены. T37 остаётся in_progress. Следующее действие — T37c по GMAIL.md; реальная настройка Google/почта отдельно согласуется.


## T37c1 — атомарные предложения из писем, 16 ноября

Добавлены domain/sources.py, application/mail_proposals.py, tests/test_mail_proposals.py и MAIL_PROPOSALS.md. Обновлены parse_update (только отдельный preserve_completed для письма), storage/sqlite.py (v12/source_links/mail_proposals), backup и миграционные заготовки в tests/test_assistant_drafts/test_attachments/test_pomodoro/test_trash_cleanup/test_weekly_statistics. Документы SPEC/GMAIL/ARCHITECTURE/DEVELOPMENT/TASKS/TESTING приведены к разделению T37c1/T37c2. QML/Request/адаптер/окно Gmail не менялись, генерация/выбор писем в UI ещё не подключены.

Строгий разбор одного предложения задачи/события, повторный разбор перед apply, preview с полями/деревом/источником. SourceRef приходит из приложения, проверяет Gmail URL/аккаунт/ID; модель его не задаёт. Создание детерминированно по ключу, новые ветки обновления имеют отдельный namespace по fingerprint. Выполненная цель сохраняет выполнение всех новых веток и дату завершения, явное снятие выполнения отклоняется. Default T36 продолжает исключать завершённые задачи.

Цель, ссылка/отпечаток/revision и квитанция сохраняются одной BEGIN IMMEDIATE. Повтор после открытия БД/одновременные подтверждения не дублируют; удалённая/ручная/параллельная правка требует нового снимка. Связь и квитанции переживают корзину/окончательное удаление, повторный apply не воскрешает цель. Ошибка записи источника/квитанции откатывает весь результат и task_identities. Backup включает метаданные, не отдельное тело письма/сырой модельный ответ/токены. Миграция v1–v11→v12 атомарна, архивы v9/v10/v11/v12 поддерживаются; настоящий архив v11 проверен отдельно.

Проверки: полный pytest — 462 passed (235,36 с), /tmp/ritm-t37c1-suite.log. Финальный чистый новый набор после уточнения preview/реального архива v11 — 22 passed (0,99 с), /tmp/ritm-t37c-final-core. Новый набор + прежние окна Gmail/правок задач на Cinnamon/X11 — 24 passed (18,98 с), /tmp/ritm-t37c-native.log. Ранее миграции/backup/черновики/T36 — 60 passed (25,42 с). Пересекающиеся прогоны не суммировать. Финальные Ruff check/format (146 файлов), qmllint 14 QML, diff --check passed. Новый UI не создавался; прежние GUI-сценарии программно пройдены, нового визуального оформления не заявлять. Личный профиль/реальная почта/ИИ/платные запросы/Windows/Wayland/standalone не использовались.

Законченный шаг сохраняется локальным коммитом `feat: persist confirmed mail proposal sources atomically` (ID — git log). Чужое форматирование TASKS и assets/theme_* исключить из коммита. T37/T37c остаются in_progress, следующий шаг T37c2 по границам выше.


## Корректировка Telegram — 18 ноября 2026

Пользователь отменил Telegram как источник сообщений/MCP. T38 помечен cancelled, его номер сохранён для истории; T39 зависит от T37/T16, а не от отменённого T38. Gmail T37 и текущий следующий шаг T37c2 сохраняются. Регистрация/вход через Telegram, подключение устройств и Mini App через бота остаются в T41–T42 вместе с согласованной синхронизацией задач/календаря. Доступ к чатам/непрочитанным сообщениям для них не требуется и не входит в объём.

Изменены только docs/TASKS.md, SPEC.md, MAIL_PROPOSALS.md и STATUS.md. Проверки документов: согласованность отмены/зависимостей и diff --check; тесты приложения не запускались, код/данные не менялись. Изменения сохраняются локальным коммитом `docs: cancel Telegram message source integration` (ID — git log). Чужое форматирование TASKS и assets/theme_* исключить. Следующее действие при продолжении разработки — T37c2 по MAIL_PROPOSALS.md.


## T37c2 — пользовательский поток писем, 18 ноября

Добавлены application/mail_context.py, ui/mail_assistant.py, QML MailProposalPane.qml, test_mail_assistant.py/ui_mail_assistant_scenario.py. Изменены Request/Mock/ChatGPTAdapter (operation mail), Assistant/Gmail/Connection controllers, GmailPane/AssistantDialog/Main/CalendarPane, TaskController/Calendar view; атомарный apply дополнен проверкой снимка пересечений без миграции (SQLite v12). Документы приведены к готовому потоку, T37/T37c/T37c2 отмечаются done после проверок. T38 cancelled сохраняется.

Одно выбранное письмо/один запрос/одно предложение. Источник/модель разделены, отдельное согласие на каждую передачу, публичный snapshot активных задач и связанная цель (включая выполненную), без обычной истории/навыка/файлов/других писем/произвольных заголовков/токенов. Перед вызовом проверяются контекст/лимиты/source_state, unchanged/unavailable не отправляются. Уточнение answer не даёт apply. Поля задачи/дерево/веса/событие редактируются обычными контролами, повторный разбор/preview до отдельного подтверждения. Источник доступен в карточке/редакторе календаря, браузер по ссылке в проверках не открывался.

Отмена/закрытие/смена письма/модели/аккаунта отбрасывают поздний ответ; формы/письмо/черновик очищаются, в обычную историю не пишутся. Вход в аккаунт помощника блокирует отправку; подтверждённая запись блокирует смену источника/модели до завершения. Текущее время внедряемое, network/parse/edit/apply в worker. События предупреждают о пересечениях, снимок соседей повторно проверяется в BEGIN IMMEDIATE. Старые квитанции/источники/устаревший baseline защищают данные после перезапуска.

Проверки: полный pytest — 468 passed (205,14 с), /tmp/ritm-t37c2-suite.log. Gmail/старые T36/ядро/новый UI на Cinnamon/X11 — 65 passed (32,18 с), /tmp/ritm-mail-final-native.log. Уточнённый редактор с переключением завершённой задачи на событие — 6 passed (18,93 с), /tmp/ritm-mail-visual.log. Финальные очистка формы/смена письма/внедряемые часы и редакторы на X11 — 6 passed (18,54 с), /tmp/ritm-mail-final-visual.log; отдельная проверка очистки — 1 passed (18,86 с). Числа пересекаются, не суммировать. Финальные Ruff check/format (150 Python-файлов), qmllint 15 QML и diff --check — passed. Осмотрены mail-task-preview.png/mail-narrow.png в /tmp/ritm-mail-final-native/test_mail_assistant_gui_and_re0. Светлая/тёмная тема, 640×480/150%, подменные Google/модель, синтетические профили, новый процесс без автогенерации. Настоящие аккаунты/письма/ИИ/платные API, Windows/Wayland и standalone не проверены.

Осмотрены также mail-event-preview.png/mail-editor-narrow.png в /tmp/ritm-mail-visual/test_mail_assistant_gui_and_re0. Законченный шаг сохраняется локальным коммитом `feat: generate and review proposals from selected Gmail messages` (ID — git log). Собственные файлы/статусы включены; чужое форматирование TASKS и assets/theme_* исключить. Следующее действие — пользовательская проверка и согласование T39, как указано выше.


## T39a — первый набор решений, 18 ноября

Пользователь описал магазин, 1×1 растения/2×2 деревья, бесплатную смену грунта пустых клеток, четыре стадии роста от покупного удобрения, изометрию/пиксельный стиль, валюту за труд с основным вкладом времени и пределом 12 ч, сохранение наград/учёт долга после удаления времени, цель 80% поля, ориентир 52 ч в неделю, косметические открытия, отключение и отдельную БД с 12 месяцами/сохранением понравившегося сада. Подробности в SPEC S16/GARDEN_RULES.md. Неоднозначности не превращены в готовую формулу.

Созданы docs/GARDEN_RULES.md и GARDEN_VISUALS.md (задание/стартовый промпт для отдельного дизайнерского чата). T39a in_progress, T39v todo; T39-код не начат. Изменены только документы. Проверка — согласованность ID/ссылок и diff --check, тесты приложения не нужны. Шаг сохраняется локальным коммитом `docs: record garden mechanics and separate visual brief` (ID — git log). Чужое форматирование TASKS и assets/theme_* исключить. Следующее действие — уточнить открытые правила и утвердить формулу/каталог.


## T39a — второй набор решений и проект экономики, 18 ноября

Приняты ответы пользователя: поле/80 клеток/вода, два посаженных дерева, стартовый каталог/продажа/инвентарь/единое удобрение, основной доход времени+небольшая надбавка завершения, веса/сложность 5/минимум без времени, общий предел 12 ч/перенос долга, цель 208 ч. Базовые достижения дают стартовые монеты, некоторые другие достижения тоже дают валюту; большинство постоянные, темы открываются навсегда. Валюта/открытия переносятся, имущество остаётся в прошлом месяце. Отключение без ретроначисления, отдельная БД/12 месяцев/20 избранных и достижения/каталог, обычные backup/экспорт. Подробности SPEC/GARDEN_RULES; графическое задание обновлено, можно готовить образцы.

Создан GARDEN_ECONOMY.md как НЕУТВЕРЖДЁННОЕ предложение: 10 монет/5 мин, надбавка 2%×сложность, растение 80/дерево 320/удобрение 10, дозы 4/8/16 (дерево ×4), 28 800 монет за полный участок; достижения/условия тем/бабочки/поведение избранного тоже требуют подтверждения. Арифметика проверена отдельно, это не тесты приложения. Код/профиль не менялись. Шаг сохраняется локальным коммитом `docs: refine garden rules and propose balanced economy` (ID — git log); исключить чужое форматирование TASKS и assets/theme_*. Следующее действие — подтверждение или корректировка предложения, T39a остаётся in_progress.


## T39a — экономика утверждена, 18 ноября

Пользователь подтвердил предложение GARDEN_ECONOMY.md. Файл, SPEC/GARDEN_RULES/GARDEN_VISUALS обновлены: коэффициенты/цены/дозы/пороги и открытия теперь приняты, не проект на согласование. T39a done; ближайшая работа разделена на T39b (модель/отдельное хранилище), T39c (начисления/достижения), T39d (UI/графика), T39e (архив/избранное/экспорт/backup). Графику T39v можно готовить отдельно; её технический экспорт ещё согласуется.

В этом шаге только документы, код/базы/данные не менялись. Проверены ссылки/статусы и diff --check, тесты приложения не запускались. Сохранение — локальный коммит `docs: approve garden economy and sequence implementation` (ID — git log); чужое форматирование TASKS и assets/theme_* исключить. Следующее действие — T39b при продолжении разработки.

## T39v — первый художественный образец, 18 ноября

Пользователь принял основу: поверхность 64×32, толщина земли 8, холст тайла 64×40 с привязкой (32,16), растения 64×96/(32,80), дерева 160×192/(80,160), PNG/прозрачность для будущих экспортов; камень/фонарь/забор 1×1, скамейка 2×1. Детали в GARDEN_VISUALS.md. Встроенным image_gen создан художественный лист assets/garden/samples/garden-sample-01.png; точный промпт рядом в sample-01-prompt.md.

Осмотрен результат: травяной тайл/соседние клетки, четыре стадии ромашки и дуба, композиция с перекрытиями. Ограничения: трава довольно пёстрая; нижняя композиция имеет другой масштаб; лист на непрозрачном фоне, не производственный атлас. Точные размеры отдельных спрайтов, alpha, диагонали 2:1 и привязки этим листом не подтверждены. Проверены формат/размер общего PNG и diff --check; тесты приложения и запуск UI не требуются и не выполнялись. Код/правила/личный профиль не изменены.

Изменены GARDEN_VISUALS.md, TASKS.md (только строка T39v), STATUS.md, добавлены образец и промпт. Шаг сохраняется отдельным локальным коммитом `art: add first garden visual review sample` (ID — git log). TASKS.md содержит исходные чужие правки, поэтому остаётся вне этого коммита вместе с обновлением T39v; чужие assets/theme_* также не включены. Следующее действие — пользовательский отзыв на образец; затем точные пробные экспорты и проверка 1×/2× до полного каталога.

## T39v — увеличенный дуб и стиль по референсу, 18 ноября

Пользователь принял первый образец с правками: увеличить дерево и приблизить стиль к приложенному изображению. Подготовлены встроенным image_gen лист garden-sample-02.png (1536×1024 RGB) и отдельный вид garden-scene-02.png (1402×1122 RGB), оба в assets/garden/samples; точные промпты рядом. Крупные пиксельные пятна, тёмно-зелёные тени, плотная крона, спокойнее трава; дуб без плодов. Основание 2×2 сохранено, предложен больший холст 192×256/(96,224), который ещё требует подтверждения.

Оба изображения визуально осмотрены: четыре стадии ромашки/дуба на листе; отдельная сцена показывает более высокое дерево рядом с тремя ромашками. Нижняя композиция листа имеет уменьшенное дерево и для проверки масштаба не используется. Это художественные образцы, не прозрачные игровые спрайты; точные пиксельные размеры/стыки/привязки требуют проверки при экспорте. Проверены форматы общих PNG и diff --check; приложение/UI не запускались. Код/правила/данные не менялись.

Изменены GARDEN_VISUALS.md, STATUS.md, строка T39v в TASKS.md; добавлены два PNG и два промпта. Сохранение — локальный коммит `art: enlarge garden oak and match pixel reference` (ID — git log). TASKS.md с прежними чужими правками и assets/theme_* исключены из коммита; строка T39v остаётся незакоммиченной. Следующее действие — пользовательская оценка образца 02/сцены и подтверждение большего холста; массовый каталог не начинать до согласования.

## T39v — образец 02 утверждён, 18 ноября

Пользователь подтвердил новый вариант после просмотра листа стадий и отдельной сцены. Зафиксированы утверждение стиля/размера дерева и холст 192×256/(96,224), основание 2×2, прежние размеры тайла/ромашки и footprint декора. Согласование художественного образца завершено; T39v целиком остаётся in_progress, поскольку точные PNG и полный каталог ещё не подготовлены.

Изменены только GARDEN_VISUALS.md, STATUS.md и строка T39v в TASKS.md. Проверка — согласованность актуальных параметров и diff --check; приложение/UI не запускались. Сохранение — локальный коммит `docs: approve garden sample and enlarged tree canvas` (ID — git log). TASKS.md содержит прежние чужие правки, поэтому остаётся вне коммита вместе со строкой T39v; assets/theme_* не затронуты. Следующее действие — девять точных пробных PNG и техническая проверка 1×/2× перед полным каталогом; повторное согласование уже принятых видов/размеров не требуется.

## T39v — девять точных пробных PNG, 18 ноября

По указанию пользователя подготовлен assets/garden/probe-v1: один травяной тайл 64×40/(32,16), ромашка daisy_01–04 по 64×96/(32,80), дуб oak_01–04 по 192×256/(96,224). Девять исходных растров созданы встроенным image_gen, сохранены с исходной alpha в sources/, промпты в prompts.json. Экспортные PNG имеют двоичную alpha и до 16 цветов без дизеринга; выполнены обрезка/уменьшение без сглаживания/размещение на точной привязке. Цвета исходного тайла уложены в точный ромб 64×32 с боковинами 8 px. Экспортные операции не добавлены в код приложения.

manifest.json фиксирует ID/стадии/footprint/грунт/холсты/привязки/границы/экспорт/SHA-256. В review/ по три листа (стадии, сцена, стыки) в 1×/2×, все собраны из тех же PNG с одним масштабом объектов. Полный набор упакован в локальный artifacts/garden/ritm-garden-probe-v1.zip (игнорируется Git).

Автоматические проверки: девять точных размеров, прозрачность 0/255, палитры/контрольные суммы, отсутствие обрезки, непрозрачное основание на привязке, увеличение размеров всех стадий, общие холсты/привязки внутри вида; все пиксели трёх 2× листов совпадают с точной репликацией 1×. На укладке 3×3 проверены 10 944 непрозрачных пикселя, дыр/лишних пикселей нет. verification.json — passed. Осмотрены стадии и сцена в 1×/2×, стыки в 2×: стадии читаются, дуб около четырёх высот ромашки, крона не обрезана; видимых ореолов/щелей нет. Архив проверен на целостность и состав. Это проверки артефактов, приложение/GUI/Windows не запускались.

Изменены GARDEN_VISUALS.md, STATUS.md, строка T39v в TASKS.md; добавлен probe-v1 с девятью игровыми PNG, девятью исходниками, шестью листами, README/manifest/prompts/verification. Сохранение — локальный коммит `art: export exact garden probe sprites and verify tiling` (ID — git log). TASKS.md с исходными чужими правками и assets/theme_* исключены; строка T39v остаётся незакоммиченной. Код/правила/личные данные не менялись. Точный экспорт ещё не получал пользовательского отзыва; T39v целиком in_progress, поскольку остальной каталог, грунты/переходы, декор и темы не подготовлены. Следующий шаг — возможные правки точного образца, затем полный утверждённый каталог.

## T39v — остальные растения и сакура, 18 ноября

Пользователь одобрил пробный экспорт и поручил остальные растения, вторым деревом выбрал сакуру. Созданы 24 новых PNG: мак/папоротник/морковь/тыква/кувшинка/сакура по четыре стадии. Полный дневной набор assets/garden/plants-v1 содержит 32 растительных спрайта (включая прежние ромашку/дуб) и неизменный вспомогательный grass.png, 33 исходника, три использованных художественных референса, шесть листов 1×/2×, README/manifest/prompts/verification. Встроенный image_gen, alpha исходников сохранена; экспорт — точные прежние холсты/привязки, ближайший пиксель, alpha 0/255, до 16 цветов без дизеринга. У кувшинки привязка — центр плавающего листа, у остальных контакт стебля/ствола с грунтом.

Сакура уточняет прежний цветущий вид, не добавляет девятый вид, не меняет экономику/грунт/2×2. Название согласовано в SPEC/GARDEN_RULES/GARDEN_VISUALS. В PNG растений нет грунта, морковь/тыква помечены tilled_soil, кувшинка water. Нейтральные ромбы на листах — направляющие, не новые грунтовые ассеты.

Автоматические проверки: 33 PNG — состав/холсты/alpha/палитры/SHA-256; 32 растения без обрезки, с правильными footprint/грунтом/привязкой; у восьми видов все четыре стадии возрастают по ширине/высоте и сохраняют холсты/привязки. Три пары листов точно повторяют пиксели в 2×. Девять прежних PNG и их исходники побайтово совпадают с probe-v1. verification.json — passed. Осмотрены plants и trees в 1×/2×, adults в 2×: виды/стадии читаются, сакура с полной розовой кроной, кроны целиком в холстах, масштаб общий, видимых ореолов нет. Архив artifacts/garden/ritm-garden-plants-v1.zip проверен на целостность, состав и контрольные суммы игровых PNG. Это проверки артефактов; приложение/GUI/Windows не запускались.

Изменены GARDEN_VISUALS.md, GARDEN_RULES.md, SPEC.md, STATUS.md и строка T39v в TASKS.md; добавлен plants-v1. Сохранение — локальный коммит `art: complete garden plant catalogue with sakura` (ID — git log). TASKS.md с прежними чужими правками и assets/theme_* исключены; строка T39v остаётся незакоммиченной. Архив локальный, игнорируется Git. Код приложения и игровые правила не менялись. Растительный каталог в дневной палитре готов к пользовательскому просмотру. T39v остаётся in_progress: грунты/переходы, декор/удобрение, остальные палитры и эффекты ещё впереди; следующий шаг — возможные замечания к растениям, затем отдельная работа над грунтами.


## T39b — модель и отдельное хранилище сада, 18 ноября

- Реализованы domain/garden.py, storage/garden.py и tests/test_garden.py: каталог шести растений/двух деревьев по plants-v1, поле/грунты/инвентарь/геометрия, покупки/удобрение/рост/продажа, точные дроби валюты, фиксируемая цель 80 взрослых клеток. Собственная SQLite v1: снимок месяца, глобальный кошелёк/revision и квитанции, атомарные операции/повторы. Основная tasks.sqlite3 остаётся v12.
- Контракт/границы — новый GARDEN_CORE.md; обновлены ARCHITECTURE, SPEC, GARDEN_RULES, GARDEN_ECONOMY, DEVELOPMENT, TESTING, TASKS и STATUS. Все 32 PNG сверены по SHA-256/стадиям/грунтам/footprint; графика не менялась. Декор пока покупается в инвентарь без размещения до утверждения footprint.
- Финальный полный pytest: 506 passed (216,44 с), /tmp/ritm-t39b-complete.log. Новые 38 проверок прошли отдельно; совместный набор garden/appearance/desktop/ui_fixes — 47 passed (24,31 с). Linux Cinnamon/X11: appearance с перезапуском + Gmail на подмене — 2 passed (12,92 с); осмотрены узкие окна 640×480/150%. Ruff check/format 162 файла, qmllint 15 QML, diff --check passed. Это отдельные прогоны, не сумма уникальных проверок.
- Первый общий прогон: 502 passed/4 failed; отдельно воспроизведено отсутствие selected в пустом состоянии Gmail при запуске без assistant. В GmailPane.qml добавлено selected=-1; прежние проверки не ослаблялись, финальный общий прогон passed. Остальные предупреждения о недоступных необязательных контроллерах не скрывались.
- Ограничения: обычный запуск пока не открывает GardenStore, пользовательская БД сада не создана. Нет реальных начислений/достижений/лимита/долга/переключателя сада (T39c), UI (T39d), ротации/избранного/экспорта/backup (T39e). Данные пользователя, настоящие Google/ИИ и платные вызовы не использовались. Windows/Wayland и standalone не проверены.
- Изменения сохраняются локальным коммитом `feat: add garden model economy and isolated storage` (ID — git log). Чужое форматирование TASKS и незавершённые assets/theme_* исключены из коммита. Точное следующее действие — T39c по указанию в начале STATUS.

## T39v — грунты, украшения, удобрение и макеты, 19 ноября

Пользователь поручил оставшиеся грунты/переходы, четыре украшения, удобрение и общий дизайн вкладки. Подтвердил спокойные панели/обычный текст с пиксельным садом, естественный берег, декор на траве и грядке без воды. Размеры декора: камень/фонарь/секция забора 1×1, скамейка две клетки по оси ↗/↙ (локально 2×1). В принятом базисе её смещения [[0,0],[0,1]]; модель эти условия ещё не использует.

Готов environment-v1: 66 PNG (3 грунта, 45 сочетаний краёв, 12 внутренних углов, 4 украшения, удобрение 64×64/32×32), семь исходников встроенного image_gen, промпты/референс, манифест, README и три пары листов 1×/2×. Тайлы 64×40/(32,16), поверхность 64×32/толщина 8; трава без изменения. Декор без грунта/ореола, цены/числа не вшиты в изображения. Фонарь статичный; забор стыкуется с точным шагом (32,-16). rock.png соответствует catalog_kind=stone. Полные холсты/привязки/грунты/смещения — в манифесте.

Готов design-v1: десять PNG-макетов и редактируемых SVG (светлый/тёмный основной вид, инвентарь, пустой сад, магазин удобрения, достижения, архив, узкие светлый/тёмный 640×480 и магазин-панель), layout.json/DESIGN.md и 17 предметных миниатюр. Цвета существующего Appearance.qml прочитаны без изменения. Макеты используют реальные игровые PNG в одном масштабе; узкое окно показывает фрагмент 1× с предлагаемым перемещением. Вся история/показатели искусственные, это не работающий интерфейс. Остальные палитры ассетов/эффекты ещё не подготовлены.

Проверки: 66 размеров/alpha 0–255/палитр ≤16/SHA-256; 57 накладок внутри верхней поверхности и без изменения силуэта; смешанная укладка 3×3 без дыр/лишних пикселей; сокеты забора совпадают точно; три пары листов с точным 2×; все 33 прежних PNG растений/тайл неизменны. Для десяти макетов проверены размеры, области внутри холстов, совпадение PNG с SVG. verification.json обоих наборов passed. Осмотрены компоненты/маски/сцена и все десять макетов, исправлены иконки стадий инвентаря, недоступная покупка без средств и разделители целей. Мышь/клавиатура/GUI/QML/Windows не проверялись; тесты приложения не запускались, код не менялся.

Передача — assets/garden/HANDOFF.md. Общий архив artifacts/garden/ritm-garden-environment-design-v1.zip: 160 файлов, 6 862 613 байт; целостность и 99 контрольных сумм игровых PNG проверены. Архив содержит environment-v1/design-v1 целиком и прежние растения sprites/manifest для передачи; исходники растений остаются в прошлом полном архиве. Архив локальный, игнорируется Git.

Изменены GARDEN_VISUALS, GARDEN_RULES, SPEC, GARDEN_CORE, STATUS и строка T39v в TASKS; добавлены environment-v1/design-v1/HANDOFF. Код приложения/зависимости/профиль не менялись. Новое условие грунтов декора согласовано пользователем и записано только в требованиях. Шаг сохраняется локальным коммитом `art: add garden terrain decor and interface mockups` (ID — git log); TASKS с прежними чужими правками и assets/theme_* исключены, строка T39v остаётся незакоммиченной. Следующее действие — пользовательский отзыв на новые изображения и статичные макеты; затем отдельные палитры/эффекты. T39v целиком остаётся in_progress, реализацию T39c–T39e здесь не начинать автоматически.


## T39c1 — журнал оплаты времени, 19 ноября

- domain/garden_rewards.py: чистый RewardLedger/TimeReward; окна включения, обрезка истории/выключенных промежутков, пятиминутный остаток, общий дневной предел 12 ч, сохранённый оплаченный максимум и переносимый долг. Части интервалов распределяются по настоящим местным полуночам, включая DST. Перевод часов назад отклоняется без изменения выплат.
- storage/garden.py: миграция garden.sqlite3 v1→v2 с singleton garden_reward_state. Сверка полного согласованного снимка, кошелёк/revision и квитанция UUID — одна транзакция. Повтор UUID/снимка не платит второй раз; отказ квитанции откатывает журнал и кошелёк. Миграция не меняет прежнее имущество/кошелёк/квитанции и не включает сад. Основная tasks.sqlite3 остаётся v12.
- tests/test_garden_rewards.py: 28 новых проверок. Совместный garden-набор 66 passed (1,10 с). Финальный полный pytest 534 passed (227,77 с), /tmp/ritm-t39c1-suite.log. Ruff check/format 167 файлов, diff --check passed. Проверены долг через день/месяц/новый процесс, дневной предел, окна/выключение/поздние записи, 23/25-часовые дни, конкуренция/повтор/устаревшая revision, отказ записи, миграция и повреждённый журнал без сброса.
- Обновлены ARCHITECTURE, GARDEN_CORE, GARDEN_ECONOMY, GARDEN_RULES, SPEC, DEVELOPMENT, TESTING, TASKS и STATUS. T39c детализирован на T39c1–T39c3; T39c целиком ещё in_progress. Контракт reconcile_focus принимает полный согласованный снимок рабочих интервалов, не порцию изменений. Его нельзя вызывать на обычном профиле до согласованного источника/журнала событий и backup/restore двух БД.
- Ограничения: реальные события/распределение по корням/надбавки завершения — T39c2; достижения/открытия/приветственные монеты/настройка/worker — T39c3. Обычный запуск не открывает GardenStore, пользовательская база сада не создавалась. QML/графика не менялись, новый ручной осмотр/qmllint/Windows/Wayland/standalone не выполнялись. Профили временные; настоящие Google/ИИ/платные запросы не использовались.
- Шаг сохраняется локальным коммитом `feat: persist garden focus reward ledger` (ID — git log). Чужое форматирование TASKS, незакоммиченная строка T39v и assets/theme_* исключены. Точное следующее действие — T39c2 по указанию в начале STATUS.

## T39c2a — источник задач/фокуса и доставка, 19 ноября

- Реализованы storage/garden_source.py (подписка/события/согласованный baseline), storage/garden_source_state.py (кодек зеркала), application/garden_events.py (переход/сервис доставки). TaskStore v13 пишет события в транзакции дерева/фокуса; отдельный GardenStore v3 атомарно хранит курсор/зеркало, время, кошелёк/revision и квитанцию. Схемы мигрируют без сброса данных и без включения сада.
- Изменены storage/sqlite.py, storage/garden.py, storage/backup.py и старые downgrade-заготовки в tests/test_assistant_drafts.py, test_attachments.py, test_garden_rewards.py, test_mail_proposals.py, test_pomodoro.py, test_trash_cleanup.py, test_weekly_statistics.py. Контракт — GARDEN_EVENTS.md; обновлены ARCHITECTURE/GARDEN_CORE/SPEC/DEVELOPMENT/TESTING/TASKS/STATUS.
- tests/test_garden_events.py: 20 новых проверок. Смешанный новый/старый набор 132 passed (20,04 с), отдельные v1/v2/v3 проверки также прошли. Ruff check/format 172 файла, diff --check passed. Первый полный прогон 546 passed/6 failed из-за подготовки трёх старых баз, создаваемых сразу в v1/v2/v3; исправлено, отдельный календарный набор 30 passed и v1 2 passed. Это разные прогоны, не сумма уникальных тестов.
- Итоговый полный pytest: 554 passed (230,57 с), /tmp/ritm-t39c2a-complete.log. Шаг сохраняется локальным коммитом `feat: deliver garden time rewards from task events` (ID — git log). Чужое форматирование TASKS, незакоммиченная строка T39v и assets/theme_* исключены. Точное следующее действие — T39c2b по указанию в начале STATUS.
- Обычный профиль/подписка/сад не включались; всё проверено на временных базах. QML/графика не менялись; нового ручного осмотра, qmllint, Windows/Wayland/standalone не было. Настоящие Google/ИИ и платные запросы не использовались. Надбавки завершения/отнесение базы к корням — T39c2b, достижения/worker/настройка/backup двух БД — T39c3. Прямой протокол T39c1 после привязки источника заблокирован; ранее использованный автономный журнал не привязывается без явной миграции.


## T39c2b — распределение оплаты и надбавки, 19 ноября

- Domain/garden_payments.py хранит принадлежность основной оплаты корням, очередь неоплаченных частей и claims получателей; проверяет точные суммы против журнала времени. Application/garden_events.py применяет распределение/новые завершения в том же чистом переходе. Storage/garden.py/ garden_source_state.py мигрируют отдельную БД v3→v4, сохраняют payments/claims вместе с курсором/журналом времени/кошельком/квитанцией. Основная TaskStore остаётся v13.
- За 2 ч/сложность 5 выплачивается 240+24; ветки 60/40 делят надбавку 14,4/9,6 без повторной общей награды. Старый claim не пересчитывается при изменении сложности/веса/времени. UUID ветки фиксируется даже при нулевой награде, сумма долей корня не более 100%. Долг не финансирует базу другого корня; остаток переносится с принадлежностью. Baseline/восстановление/выключенные завершения не награждаются задним числом.
- Для обработанного прототипа v3 миграция не угадывает старую принадлежность: GardenEventService проверяет все прежние события по квитанциям/часовому поясу, сверяет зеркало и время, восстанавливает только базу/очередь без изменения денег/покупок и без исторических надбавок. При несовпадении обработка останавливается без сброса данных.
- tests/test_garden_payments.py: 29 новых проверок. Совместный набор 115 passed (8,53 с); Ruff check/format 174 файла, diff --check passed. Итоговый полный pytest: 583 passed (270,54 с), /tmp/ritm-t39c2b-suite.log. Шаг сохраняется локальным коммитом `feat: allocate garden focus payments and completion bonuses` (ID — git log). Чужое форматирование TASKS/незакоммиченная строка T39v и assets/theme_* исключены. Точное следующее действие — T39c3 по указанию в начале STATUS.
- Обновлены SPEC, GARDEN_CORE/GARDEN_EVENTS/GARDEN_ECONOMY, ARCHITECTURE/DEVELOPMENT/TESTING/TASKS/STATUS; прежний сценарий test_garden_events.py теперь ожидает один минимум 5 монет при повторных отметках. Обычный профиль/worker/настройка/достижения ещё не подключены (T39c3), UI — T39d. Данные пользователя, настоящие Google/ИИ/платные вызовы не использовались; QML/графика не менялись. Нового ручного осмотра/qmllint/Windows/Wayland/standalone не было.


## T39c3a — ядро достижений, 19 ноября

- Новый domain/garden_achievements.py: immutable AchievementState/MonthProgress, чистый расчёт знакомства/первой задачи/месячных порогов и постоянных тем. Считаются уникальные UUID главных задач и только новая основная оплата времени; месяцы — местная дата исходного события начисления. Прежняя история/восстановление/выключенные интервалы не компенсируются, повтор UUID не считается в следующем месяце.
- GardenStore v5: garden_achievement_state, проверяемый achievement_snapshot и сохранение достижений с payments/claims/временем/курсором/кошельком/квитанцией одной транзакцией. Миграции не выдают монеты и не включают сад. EventReward включает фиксированные награды; GardenEventService требует явного award_achievements=True. После первой награды нельзя обрабатывать новые события старым режимом без достижений. Основная TaskStore остаётся v13.
- Новый tests/test_garden_achievements.py: 29 проверок. Совместный garden-набор 144 passed (13,04 с). Ruff check/format 176 файлов, diff --check passed. Итоговый полный pytest: 612 passed (273,98 с), /tmp/ritm-t39c3a-suite.log. Шаг сохраняется локальным коммитом `feat: award garden achievements and permanent theme unlocks` (ID — git log). Чужое форматирование TASKS/строка T39v и assets/theme_* исключены. Точное следующее действие — T39c3b по указанию в начале STATUS.
- Обновлены application/garden_events.py, domain/garden_payments.py, storage/garden.py, старые v1/v2/v3 заготовки трёх garden-тестов, SPEC/GARDEN_CORE/GARDEN_ECONOMY/GARDEN_EVENTS, ARCHITECTURE/DEVELOPMENT/TESTING/TASKS/STATUS; контракт — новый GARDEN_ACHIEVEMENTS.md.
- Обычный профиль/worker/настройка/Appearance не подключены: далее согласованный backup обеих БД T39c3b, затем живой worker/явное включение/темы T39c3c. Сад автоматически не включается, обычный запуск не создаёт его базу. Telegram-награда ждёт T41. Пользовательские данные, настоящие Google/ИИ и платные вызовы не использовались; QML/графика не менялись, ручной UI/qmllint/Windows/Wayland/standalone не проверялись.

## T39c3b — парные копии/восстановление, 19 ноября

- Новый storage/profile_backup.py: format-2 с обеими БД, согласованные снимки под write-reservation в порядке tasks→garden с отдельными SQLite backup connections, валидация схем/данных/UUID/курсора/времени. Старый format-1 поддерживается; текущий сад сохраняется только при совместимом префиксе. Новые source UUID и namespace квитанций защищают от пакетов до restore.
- Новый storage/profile_guard.py: запрет обычных операций до/после SQL при pending-маркере. TaskStore/GardenStore используют guarded connection. Backup использует raw connections для служебных работ, durable prepared/committed/rolled_back-план со страховочными БД и повторяемым восстановлением. Source/Garden данные не открываются в смешанном состоянии; startup-worker ui/tasks.py сначала вызывает recover_profile. Ключи/история ИИ не добавлены в архив.
- GardenStore v6 добавляет garden_source_binding, включая привязку пустого сада до первого события. Миграция v5 сохраняет деньги/имущество/claims/достижения; основная БД остаётся v13. Старые v1/v2/v3/v4 garden-заготовки дополнены удалением новой таблицы. QML-подтверждение явно сообщает о саде/монетах/достижениях.
- tests/test_profile_backup.py — 22 новых проверки; также новый ui_paired_backup_scenario.py. Предварительный смешанный набор 169 passed (45,68 с), отдельные миграция/нулевой курсор 2 passed (0,77 с). Native X11 профиль/обычная копия 2 passed (12,42 с); осмотрены обычный светлый и 640×480/150% тёмный диалоги. Ruff check/format 181 файл, qmllint 15 QML, diff --check passed. Итоговый полный pytest: 634 passed (315,86 с), /tmp/ritm-t39c3b-suite.log. Шаг сохраняется локальным коммитом `feat: back up and recover task and garden databases together` (ID — git log). Чужое форматирование TASKS/строка T39v и assets/theme_* исключены. Точное следующее действие — T39c3c по указанию в начале STATUS.
- Обновлены storage/backup.py, storage/garden.py, storage/sqlite.py, ui/tasks.py, Main.qml, четыре garden migration fixtures; SPEC/ARCHITECTURE/DEVELOPMENT/TESTING/GARDEN_CORE/GARDEN_EVENTS/GARDEN_ACHIEVEMENTS/TASKS/STATUS и новый контракт PAIRED_BACKUP.md. Обычный профиль/сад не включались; все проверки на временных синтетических данных. Windows/Wayland/standalone, реальные Google/ИИ/платные вызовы не проверялись. Следующий шаг T39c3c — worker/явная настройка/темы; автоматически сад не включать.

## T39c3c — подключение сада, 19 ноября

- application/garden_runtime.py доставляет события с award_achievements=True в единственном storage-worker, публикует кошелёк/уникальные корни/оплаченные часы/месяцы/темы. garden_source_status читает единственный сохраняемый переключатель из основной БД; новых JSON/схем/зависимостей нет. TaskStore v13, GardenStore v6. Без явного выбора garden.sqlite3 не создаётся; после подписки отсутствие/повреждение не сбрасываются.
- ui/tasks.py выполняет sync после обычных действий/startup/restore, изолирует ошибки необязательного получателя от уже сохранённых задач; в окне сада отдельная ошибка/повтор. Отдельный QTimer 5 с работает только для включённого исправного сада/живого работающего фокуса, без аварийного review; живой checkpoint до ручного завершения/выключения/обычного выхода. Startup/restore не подтверждают время отсутствия. Счётчики перечитываются после restore независимо от revision/поколения.
- Main.qml добавляет окно «Сад» с включением/балансом/прогрессом и условиями открытий. Appearance проверяет достижения в worker, новый закрытый выбор недоступен; прежняя выбранная тема/масштаб сохраняются, после ухода повторный выбор требует достижения. Поле/магазин/инвентарь пока T39d. Runtime-графика не менялась; assets/theme_* остаются отдельными пользовательскими файлами.
- tests/test_garden_runtime.py: 14 новых проверок и пять Qt-режимов нового ui_garden_runtime_scenario.py; garden_support.py открывает темы в прежнем ui_appearance_scenario через настоящие события. ui_paired_backup_scenario теперь фиксирует кошелёк копии до награждаемой новой задачи и проверяет +300 при отмене/возврат при restore. Предварительно 108 passed/1 failed (устаревшее ожидание этой суммы); исправленный paired GUI отдельно 1 passed (8,55 с), native 1 passed (7,90 с). Native новые режимы/прежнее оформление: 5 passed (32,09 с), три скриншота осмотрены (светлый, тёмный 640×480/150%, закрытая тема). Итоговый полный pytest: 648 passed (337.61 с), /tmp/ritm-t39c3c-final-suite.log. Предварительный полный набор без последнего closing_restore: 647 passed (340,75 с); не суммировать как уникальные тесты.
- Ruff check/format 187 Python-файлов, qmllint 15 QML и diff --check пройдены. Всё на временных синтетических профилях; личный сад/Google/ИИ/платные вызовы не использовались. Windows/Wayland/новая standalone-поставка/физический сон не проверялись. Шаг сохраняется локальным коммитом `feat: connect garden rewards and achievement-gated themes` (ID — git log). Пользовательское форматирование TASKS/строка T39v и assets/theme_* исключены. После T39c3c следующий T39d: прочитать GARDEN_VISUALS/manifest/HANDOFF и реализовать поле/магазин/инвентарь с утверждёнными привязками декора; ротация/избранное/экспорт — T39e.

Финальная проверка выхода во время restore: завершение очереди не зависит от устаревшего UI-снимка. Worker сбрасывает собственный флаг доверия при startup/restore; queued close не подтверждает часы архивной активной сессии. Новый closing_restore Qt-сценарий прошёл отдельно (3,01 с). Последний live-сценарий дополнительно проверяет OSError и неожиданный RuntimeError получателя: оба не мешают сохранению задачи, повтор успешен; native 1 passed (7,90 с). После этой правки итоговый полный прогон — 648 passed (337.61 с), /tmp/ritm-t39c3c-final-suite.log. Closing_restore также прошёл native X11: 1 passed (2,04 с).

## T39d1 — геометрия декора и графический слой, 20 ноября

- Domain/garden.py: Product.cell_offsets/allowed_terrain, утверждённая скамейка ((0,0),(0,1)), прочий декор 1×1, оба допустимых грунта. Границы/пересечения/защита смены грунта относятся ко всем занятым клеткам. Декор не растёт/не продаётся, не входит в лимит/прогресс растений. JSON/схемы v13/v6/цены/награды прежние.
- Новый platform/garden_assets.py загружает 98 игровых PNG из установленного пакета или исходников, проверяет размеры/привязки/SHA-256/геометрию/полноту, возвращает immutable каталог. rock→stone без нового товара. Новый ui/garden_scene.py — чистая проекция тайлов/переходов/внутренних углов/предметов и выбор ромба; средние центры основания дерева/скамейки, вычисляемые границы, стабильный порядок/URI/100 клеток. Графика/манифесты не менялись.
- pyproject.toml включает только игровые папки/два манифеста в wheel, 99 PNG с вспомогательной травой (98 используются). Новый scripts/check_garden_wheel.py реально устанавливает локальный wheel без зависимостей/сети в временную папку и запускает проверку из другой кириллической папки: __file__/ресурсы установленные, 98 PNG декодированы Qt, выбор всех 100 клеток совпадает. Wheel: /tmp/ritm-t39d1-final-wheel/project_ritm-0.1.0-py3-none-any.whl; лог /tmp/ritm-t39d1-wheel-check.log. Первой ограниченной сборке не удалось получить build-requires из-за DNS; после разрешённой загрузки зависимостей офлайн-сборка успешна. uv.lock/зависимости проекта не менялись.
- Новый tests/test_garden_scene.py: 18 проверок, в том числе SQLite/replay/парный restore декора, повреждённые ресурсы, маски/углы/основания/границы/обратная проекция. Прежний test_garden.py обновлён под согласованное размещение. Совместный набор garden/scene/runtime/profile: 92 passed (54,84 с), /tmp/ritm-t39d1-combined.log. Осмотрены garden-scene.png и garden-reference-2x.png; новая проекция синтетического layout даёт 21 клетку растений/16 взрослых. В reference map[x][y], поэтому в модель переносить с явным транспонированием. Итоговый полный pytest: 666 passed (347.37 с), /tmp/ritm-t39d1-suite.log.
- Ruff check/format 191 файл, diff --check passed. Обновлены ARCHITECTURE/TASKS/SPEC/GARDEN_CORE/DEVELOPMENT/TESTING и новый GARDEN_SCENE.md. Личный профиль/Google/ИИ/платные вызовы не использовались. QML не менялся, нового qmllint/ручного GUI/X11/Windows/Wayland/Nuitka не было; визуальная проверка здесь — отрисованная Qt сцена по новым данным, не готовая вкладка. Шаг сохраняется локальным коммитом `feat: prepare garden sprites and approved decor placement` (ID — git log); следующий T39d2 (QML-поле/команды/магазин/инвентарь). Пользовательские изменения TASKS/строка T39v и assets/theme_* не включать.


## T39d2 — редактор сада, 20 ноября

- Новые qml/GardenPane.qml, ui/garden_editor.py, tests/test_garden_editor.py/ui_garden_editor_scenario.py. Изменены runtime/garden.py/ui/tasks.py/Main.qml. Страница/команды/preview/магазин/инвентарь/рост/подтверждение продажи, слой изображений 1×/2× и компактный drawer. Прежний summary доступен через «Прогресс»; полные месячные достижения — T39d3. Main скрывает только общие панели на странице сада ради места, таймеры работают в фоне.
- Видимость передаётся в worker, поздняя смена видимости доставляется после busy; ресурсы/геометрия кешируются только на открытой странице. Раздельные сигналы editor/scene предотвращают пересоздание изображений на финансовом тике. Ошибки ресурсов повторяются по явному обновлению. Конверт команды содержит UUID/revision/поколение; expected_identity проверяется внутри транзакции перед квитанцией. Сомнительный commit повторяется тем же UUID, новые действия ждут проверки.
- 8 новых проверок, исходно 8 passed (43,06 с); с перезапуском/точным отображением баланса — 8 passed (47,29 с). Совместный набор 73 passed (119,14 с); native новые/старые сценарии 10 passed (74,38 с). После исправления resize отдельный edit+reopen 1 passed (29,62 с), финальный native editor 4 passed (41,33 с). В раннем прогоне был binding loop sale Dialog (implicitHeight); исправлен явным размером, фильтры предупреждений не ослаблялись. Начальные скриншоты выявили пустую область при resize; добавлена проверка реально видимых зелёных пикселей поля и сохранение центра. Итоговый полный pytest: 674 passed (399.86 с), /tmp/ritm-t39d2-suite.log. Финальный edit+reopen native 1 passed (27,08 с), сохранённый progress native 1 passed (4,11 с); окончательные wide/narrow/drawer осмотрены в /tmp/ritm-t39d2-review-native/test_garden_editor_gui_edit_0.
- Ruff check/format 196 файлов и qmllint 16 QML проходят; diff --check passed. Личные данные/Google/ИИ/платные запросы не использовались, профили временные. Windows/Wayland/Nuitka не проверены. Пользовательские изменения TASKS/T39v и assets/theme_* исключить. Шаг сохраняется локальным коммитом `feat: add interactive garden field and shop` (ID — git log); следующий T39d3.

- Wheel повторно собран офлайн в /tmp/ritm-t39d2-wheel и проверен scripts/check_garden_wheel.py вне репозитория. Два manifest/99 игровых PNG, 98 загружены Qt; текущие GardenPane.qml/Main.qml/ui/garden_editor.py внутри архива побайтово совпадают с исходниками. Это Python-пакет с текущими зависимостями, не новый standalone-релиз.


## Передача D05 — 22 ноября

- Изменены ui/tasks.py (публичная/внутренняя занятость, очередь одного действия,
  безопасный close) и tests/gui_support.py (ожидать именно worker, а не публичную
  доступность кнопок). Новые tests/test_focus_stability.py и
  ui_focus_stability_scenario.py — реальный GUI/SQLite/барьер checkpoint.
- Два последовательных checkpoint сохраняют цвет/размер/доступность кнопок и
  прокрутку; фоновое событие не считается действием пользователя. Принятая
  команда не теряется, в том числе при закрытии. Целевые 3 passed (17,26 с),
  native 3 passed (15,28 с), native garden со снимками 1 passed (7,41 с).
- Исходный семисекундный сценарий с настоящим таймером garden/focus сначала
  воспроизводил неактивный цвет около пятой секунды, после исправления успешен.
  Осмотрены focus-stable-before/during.png в
  /tmp/ritm-focus-stability-native-images/test_background_checkpoint_kee0/.
- Полный pytest: 682 passed/5 failed (414,60 с), журнал
  /tmp/ritm-focus-stability-suite.log. Все пять отказов отдельно подтверждены на
  TaskController до изменения (9f4f938): оформление/клавиатура/подробный прогресс
  сада, возобновление истории и контекст чата. D06 todo; точные команды/журналы
  в TESTING. Не называть полный набор зелёным. Ruff/format 204 файла, qmllint
  без предупреждений, diff passed. Временные диагностические скрипты удалены.
- Обновлены ARCHITECTURE/DEVELOPMENT/TESTING/TASKS/STATUS. Схемы, экономика,
  частота сохранения, зависимости и личный профиль не менялись; QML не менялся.
  Windows/Wayland/релизная сборка не проверялись. Только локальные подмены сети.
- Шаг сохраняется отдельным локальным коммитом
  `fix: keep focus checkpoints from blocking and scrolling the UI` (ID — git log).
  Четыре пользовательские папки assets/theme_* не включать. Далее D06 по точному
  действию в начале STATUS, затем возврат к T39e.


## Передача D06/D07 — 22 ноября

- storage/appearance.py, ui/tasks.py: свободный ключ dusk, прежние theme/scale
  и правила открытий космоса/джунглей сохранены. qml/Appearance.qml — палитра,
  радиусы 14/24, общий стиль; Main.qml — выбор, навигация сверху/компактное меню,
  доступные имена, пропорции списка, ошибки формы и фокус обязательного названия.
  RitmTextField.qml — визуальный invalid без изменения доменной валидации.
- GardenPane.qml восстановлен из ed89e23 с Ritm-контролами; GardenProgress.qml
  снова подключён, использует общий диалог/месяц/нижнюю панель. tests/gui_support
  различает полное раскрытие перед кликом и прежнее центрирование при drag.
  Новые tests/test_dusk.py и ui_dusk_scenario.py проверяют пять вкладок,
  активный сад/достижения, формы, ошибки, меню, контраст и перезапуск.
- Полный pytest 689 passed (464,85 с), /tmp/ritm-dusk-final-suite.log. Первичный
  прогон прерван после ошибки заготовки drag; календарь/история/правки затем
  проверены отдельно. После последней локальной замены ComboBox/footer в
  достижениях дополнительно 6 passed (64,40 с), native 1 passed (24,66 с).
  Нативные Linux/Cinnamon/X11 кадры осмотрены и сохранены в artifacts/dusk-d07/.
  Детальные ранние/финальные результаты, включая native 5 passed и поздние
  проверки активного сада, — TESTING D06/D07; не суммировать пересечения.
- Ruff check/format 207 файлов, qmllint/diff passed. Финальный wheel установлен
  офлайн и запущен вне проекта из кириллической папки (dusk/125%, временный
  профиль, без автоматического сада); схемы v13/v6 и зависимости прежние.
  Windows/Wayland/Nuitka не проверялись, личные профили/ИИ/Google не открывались.
- Обновлены ARCHITECTURE/DEVELOPMENT/SPEC/TASKS/TESTING и docs/design/dark/
  README/DUSK.md. Прочитаны по запросу пользователя Taste и Impeccable, применены
  текстовые принципы для Operate/QML. Полные наборы INCOMPLETE: программные
  помощники/hooks не проверены/не установлены. Границы и источники — DUSK.md.
- Шаг сохраняется локальным коммитом `feat: integrate Dusk theme and unify desktop controls`
  (ID — git log). Выборочный TASKS-патч только D06/D07/результаты. Чужие четыре
  assets/theme_* и локальные PNG не включать. Далее T39e по точному действию выше.


## Передача D08 — 22 ноября

- Main.qml: одна кнопка/меню для копий, приложения, вида и компаньона, с прежними
  обработчиками инициализации диалогов. Старое «Ещё» больше не нужно.
  tests/gui_support.py открывает меню перед прежними четырьмя действиями;
  ui_dusk_scenario.py проверяет клавиатуру, четыре пункта, Escape/фокус и toggle.
- Проверенный набор 48 passed (115,54 с), после closePolicy 2 passed (27,96 с),
  native итоговый 1 passed (24,57 с). Ruff/format 207 файлов, qmllint/diff passed;
  Main.qml совпадает с офлайн-wheel. Полный pytest не повторялся; Windows/
  Wayland/Nuitka не проверялись. Только временные профили/подменные контроллеры.
- Обновлены SPEC/ARCHITECTURE/DEVELOPMENT/TESTING/STATUS/TASKS и DUSK/README
  с текущим маршрутом «Параметры → Вид». Личные настройки и четыре assets/theme_*
  не тронуты. Шаг сохраняется локальным коммитом
  `feat: group application controls in Parameters menu` (ID — git log).
  TASKS вносить только выборочным патчем D08/его результатов. Далее T39e.

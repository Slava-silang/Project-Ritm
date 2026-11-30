# Окружение, запуск и выпуск

## Windows x64 для автономного desktop

Сборка начинается в `Ritm-desktop`. Используйте PowerShell и отдельное
окружение Python 3.12. Команды, состав поставки, путь профиля и порядок
установки приведены в [инструкции Windows](../Ritm-desktop/packaging/WINDOWS.md).

## Установка новых Linux-поставок

Новая сборка содержит install_linux.py + install_launcher.py и schema metadata.
Из bundle: `python3 install_linux.py`; из исходников: `python3 scripts/install_linux.py /путь/к/bundle`.
Сначала штатно закрыть приложение. Если был --profile, указать тот же путь
установщику при каждой установке/обновлении. Рецепт и ограничения — packaging/README
каждого desktop. Установка только same-schema; миграционные обновления запрещены
до T30a3. Старый bundle без schemas надо пересобрать. Installer Python3.9+;
app запускается через menu/managed launcher без Python. User profile не копируется.

## Ярлык готового приложения Linux

Новый bundle содержит install_launcher.py. После размещения в постоянной
папке: `python3 install_launcher.py`; удалить только ярлык: добавить --remove.
Из source до пересборки: `python3 scripts/install_launcher.py /путь/к/bundle`.
Без sudo, без запуска бинарника и без чтения профиля. Python3 нужен для этого
helper, не для запуска самого standalone. Это ещё не полный T30a installer.

## Сборка двух desktop-вариантов

Перед завершением общей правки выполнить scripts/check_desktop_variants.py
и проверки затронутого поведения в обеих версиях. Правила — PROJECT_LAYOUT.md.
Собирать, находясь в нужной папке: Ritm-desktop или Ritm-desktop-server;
в обеих `uv sync --locked --group packaging --extra copilot`, затем
`.venv/bin/python scripts/build_linux.py`. Серверная папка пока не запускается:
backend ещё не реализован. Общие tests/docs остаются снаружи комплектов.

## Основная папка автономной сборки

С 30 ноября собирать offline desktop из Ritm-desktop, а не из общего корня:
`cd Ritm-desktop`, `uv sync --locked --group packaging --extra copilot`,
`.venv/bin/python scripts/build_linux.py`. Инструкция: Ritm-desktop/packaging/README.md.
В ней нет tests/docs и средств серверной синхронизации. Выходные build/dist
возникают только при сборке и не коммитятся. Проверки/отчёты хранить вне неё.
Исходники этой папки теперь отслеживаются Git workspace; внутренний .git
не создаётся. Новые автономные правки делать здесь, не повторять старый export.

## Подготовка финальной компиляции — T30p

Актуальный путь сборки описан в ../packaging/README.md. Сначала
`.venv/bin/python scripts/build_linux.py --prepare-only`, затем
`check_prepared.py build/prepared/ИМЯ` и `build_linux.py --prepared ... --dry-run`.
Без --dry-run запускается настоящая компиляция. Нужны Linux/Python 3.12,
зафиксированное окружение packaging + copilot, GCC/headers/readelf/patchelf.
Пути старой T02-поставки ниже исторические; новая поставка получает version/arch/hash.
Не считать prepare/dry-run/запуск source проверкой готового бинарного файла.
При добавлении Python/QML обновить packaging/desktop-inputs.json явно.

## Публикация standalone обновлений через GitHub

T30b1: source __version__ → stable vX.Y.Z release в Slava-silang/Ritm-Decktop.
UPDATES.md содержит процесс публикации проверенных пакетов и границу T30b.
При обычном старте один async check; skip хранится в profile/updates.ini.
Для offline-разработки: .venv/bin/python -m ritm --no-update-check.
--smoke-test всегда без update network; fake tests: pytest tests/test_updates.py.
Своего сервера или GitHub API-ключа пользователю не нужно. Подписанная установка
поверх предыдущей версии отдельно T30/T30a/T30b, Windows отдельно T32.


## T41c5e — третий блок реализован

Tasks v25/garden v7, зависимости прежние. Перед продолжением читать SYNC_BLOCK3_ACCEPTANCE.md. Backup до v24 поддержан; профиль v25 нельзя открывать старым клиентом или вручную понижать user_version. InitialMergeService требует tasks.sqlite3 именно открытого профиля, создаёт копию и review token; runtime обязан запросить выбор. Далее четвёртый блок T41c5f: worker/UI и подменный transport, не сервер.

## Calendar archive storage checkpoint

Tasks schema v24/garden v7, зависимости прежние. Новая migration не переписывает work_blocks; v23 backups поддержаны. SYNC_CALENDAR_ARCHIVE.md: подготовка local archive и root lifecycle, отдельный incoming delete resolver ещё не подключён. Перед продолжением проверить test_calendar_archive и sync tests; runtime/сервер не включать.

## Incoming deletion checkpoint

test_sync_incoming_trash.py входит в test_sync_*.py; в расширенный набор добавлены test_attachments.py/test_trash_cleanup.py. Их historical fixtures должны использовать migration_support.drop_later_task_tables: одного PRAGMA user_version недостаточно. SYNC_INCOMING_TRASH.md фиксирует ordinary deletion/prune и оставшиеся calendar/role/reward gates. Auth plan f74e61e и порядок T41c5e→runtime→server сохранены.

## Tasks schema v23 / incoming storage

Миграция v22 создаёт пустой APPLIED baseline, не копирует outgoing cache и не применяет данные. Старым клиентом профиль v23 не открывать. Backup accepts v22 и очищает metadata только в staged copy. tests/test_sync_inbound_store.py входит в test_sync_*.py; SYNC_INBOUND_STORE.md описывает gates и следующий lifecycle/ledger шаг. Real server/UI/transport не подключать.

## T41c5e: inbound preview

tests/test_sync_inbound.py входит в test_sync_*.py. Только synthetic DTO, без сети/Qt/профиля. Schema/deps прежние. SYNC_INBOUND_PREVIEW.md определяет границу: plan ещё не применяет SQLite данные, outgoing cache не заменяет APPLIED baseline.

## T41c5d принят

Контракт/приёмка SYNC_BLOCK2_ACCEPTANCE.md; test_sync_block2_acceptance входит в test_sync_*.py. Для общего набора добавлены test_planning.py и test_calendar_events.py. Чистые DTO side effects не являются сервером. Не включать real transport; следующий блок inbound/merge/rewards, затем runtime/UI и два клиента.

## Calendar preparation checkpoint

Новый tests/test_sync_block_prepare.py входит в test_sync_*.py. Fake applied receipts/full snapshot, disposable profiles, default capture off; runtime/HTTP coverage barrier сохраняется. Schema/deps не менялись. Перед продолжением: SYNC_BLOCK_PREPARE.md; next regular/history cascade acceptance и общий AI audit.

## T41c5d: calendar journal

Tasks schema v22, garden v7; миграция v21 и backup validation/sanitization обновлены. tests/test_sync_block_capture.py входит в test_sync_*.py. Перед wire resolver прочитать SYNC_BLOCK_CAPTURE.md. Transport barrier сохраняется.

## T41c5d: category capture

К expanded набору добавить tests/test_sync_category_capture.py (он входит в
 test_sync_*.py). Временные профили и fake snapshot/receipts, без модели/Google/
сервера. Schema v21/garden v7/deps прежние. SYNC_CATEGORY_CAPTURE.md описывает
проверенные category dependencies и следующий calendar hook.


## Очередь задач — первый блок принят

К целевому набору относятся tests/test_sync_queue_acceptance.py и
 tests/test_sync_offline_transfers.py (дополнительно к всему test_sync_*).
Команды, evidence и границы — SYNC_BLOCK1_ACCEPTANCE.md. Pure fake responses,
реальные disposable TaskStore/cache/queue, restart на каждом шаге. Schema v21,
garden v7/deps прежние. Следующее T41c5d: category/calendar/AI capture; сеть/реальные
аккаунты по-прежнему не включать. GuiHarness ждёт фактической готовности окна/
контрола, production UI не менялся.


## Tasks v21 / full snapshot cache

Миграция v20→21 добавляет cache, сохраняет прежнюю очередь/ledger/facts; garden v7,
зависимости прежние. К целевому набору добавить tests/test_sync_snapshot.py.
Проверяется archive v20. Прежнюю сборку к v21 профилю не подключать и user_version
не понижать. Реального server/HTTP нет, тесты работают с fake полными снимками.
Контракт SYNC_SNAPSHOT.md; GUI regression backup+regular по командам ниже.


## Tasks v20 / durable preparation

Миграция v19→20 автоматическая, сохраняет очередь/факты, добавляет три ledger tables. Garden v7/deps прежние. К целевому набору добавить tests/test_sync_prepared.py и tests/test_sync_history_prepared.py; backup архивы v19 поддерживаются. Старую сборку к v20 профилю не подключать и user_version не понижать. Нет новой UI/сети, send barrier остаётся. SYNC_PREPARED.md.


## Reschedule — T41c5c2b1

К предыдущему целевому набору добавить `tests/test_sync_reschedule.py`.
Квитанции/vacancy/context подменные, никакого server/HTTP. Расширен action
неопубликованного v1, schemas v19/v7/deps прежние. Старый строгий клиент новый
action не пропускает; контракт — SYNC_RESCHEDULE.md. GUI regression прежний.

## Current proposals — T41c5c2a

К предыдущему набору добавить `tests/test_sync_regular_plan.py`. Контекст времени/
bases/mappings и квитанции в тестах подменные; реальных запросов нет.
API/порядок/blocked cases — SYNC_REGULAR_PLAN.md. Tasks v19/garden v7/dependencies
прежние, миграции нет. Prepare не записывает очередь и не снимает send barrier.

## History proposals — T41c5c1

К предыдущему целевому набору добавить `tests/test_sync_history_plan.py`.
Подготовка работает только с временными профилями и явно подменным context.
Tasks v19/garden v7 и зависимости прежние, миграции нет. API/границы:
SYNC_HISTORY_PLAN.md; нет нового UI/HTTP/аккаунта или снятия send barrier.

## История повторов — T41c5b

Текущая tasks schema **v19**, garden v7/dependencies прежние. К предыдущему
целевому набору добавить `tests/test_sync_history_capture.py`. Regular GUI с
capture on дополнен history rename/reopen/recomplete/delete/restore и новым
процессом. Временные профили, без HTTP/аккаунта. Миграция v18 сохраняет journal/
frozen queue, публичные копии исключают lineage. SYNC_REGULAR_CAPTURE.md.
Не понижать user_version и не включать capture вручную вместо merge/preview.

## Переходы повторов — T41c5a

Текущая схема tasks **v18**, garden v7/dependencies прежние. Добавить
`tests/test_sync_regular_capture.py` к целевому набору T41c3/T41c4 ниже.
GUI regular теперь проверяется с capture off/on. Контракт локального журнала
и барьера отправки — SYNC_REGULAR_CAPTURE.md. Миграция не подключает сеть;
факты ещё не преобразуются в Operation, на личном профиле opt-in не включать
в обход будущего merge/preview. Не понижать user_version для старой программы.

## Запись обычных задач в очередь — T41c4

Текущая схема tasks **v17**, garden v7. Миграция автоматическая, capture off.
Контракт явного opt-in/первоначального состава/ограничений — SYNC_CAPTURE.md.
Флаг предназначен для будущего проверенного подключения, не включать вручную
на личном профиле вместо первоначального preview. Нет HTTP или inbound.
Команда T41c3 ниже остаётся действующей; добавить `tests/test_sync_capture.py`.
GUI: дополнительно `tests/test_task_ui.py::test_qml_task_scenario_and_restart`
(оба варианта, capture off/on); временные профили и подменная UUID-привязка.

## Подготовка запросов очереди — T41c3

Tasks schema **v16**, garden v7/dependencies прежние. Миграция автоматическая,
но UI не включает capture/HTTP от одного запуска. API описан в SYNC_OUTBOX.md.
Старый executable может отказать читать v16: используйте отдельный старый профиль,
не понижайте user_version вручную.

`.venv/bin/pytest -q tests/test_sync_outbox.py tests/test_sync_source.py tests/test_sync_intents.py tests/test_sqlite_store.py tests/test_recurrence.py tests/test_backup.py tests/test_profile_backup.py tests/test_garden_events.py tests/test_pomodoro.py tests/test_mail_proposals.py tests/test_assistant_drafts.py tests/test_sync_projection.py tests/test_sync_transitions.py tests/test_sync_pages.py tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

GUI regression: `.venv/bin/pytest -q tests/test_backup.py::test_backup_gui_confirms_replacement tests/test_recurrence.py::test_regular_tasks_gui_and_restart`;
native Linux — та же команда с `RITM_UI_PLATFORM=xcb`. Временные профили/fake
contexts и receipts; настоящий сервер/аккаунт не используются.

## Source adapter синхронизации — T41c2

Новый storage API не вызывается QML и не отправляет данные. Использует текущий
TaskStore в его worker-потоке, явные now/CalendarRecord для preview. Описание:
SYNC_SOURCE.md; schema v15/garden v7/dependencies прежние.

`.venv/bin/pytest -q tests/test_sync_source.py tests/test_sync_intents.py tests/test_recurrence.py tests/test_sqlite_store.py tests/test_backup.py tests/test_profile_backup.py tests/test_garden_events.py tests/test_sync_projection.py tests/test_sync_transitions.py tests/test_sync_pages.py tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

GUI regular: `.venv/bin/pytest -q tests/test_recurrence.py::test_regular_tasks_gui_and_restart`;
native Linux — та же команда с `RITM_UI_PLATFORM=xcb`. Профили временные.

## Локальное хранение очереди — T41c1

Tasks schema **v15** создаётся/мигрирует автоматически, garden v7 прежняя.
Рабочий профиль не подключается к синхронизации от одного запуска. Новых
зависимостей/переменных среды/паролей нет. API/ограничения — SYNC_STORAGE.md.
Старая версия приложения может отказаться открыть v15; используйте отдельный
предыдущий профиль/архив, не понижайте user_version вручную.

Целевые проверки:
`.venv/bin/pytest -q tests/test_sync_intents.py tests/test_sqlite_store.py tests/test_recurrence.py tests/test_backup.py tests/test_profile_backup.py tests/test_garden_events.py tests/test_pomodoro.py tests/test_mail_proposals.py tests/test_assistant_drafts.py tests/test_sync_projection.py tests/test_sync_transitions.py tests/test_sync_pages.py tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py -k 'not gui'`

GUI: `.venv/bin/pytest -q tests/test_backup.py::test_backup_gui_confirms_replacement`.
Native Linux — та же команда с `RITM_UI_PLATFORM=xcb`. Все профили временные.

## Проверки проекции/хранения — T41b3

`.venv/bin/pytest -q tests/test_sync_projection.py tests/test_sync_transitions.py tests/test_sync_pages.py tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

Чистые DTO/временные тестовые данные, без профиля и сервера. SYNC_RETENTION.md
описывает явный выбор недатированной истории и разницу exclusion/retention.
Module пока не используется приложением; dependencies/миграций нет.

## Проверки истории sync — T41b2b3

`.venv/bin/pytest -q tests/test_sync_transitions.py tests/test_sync_pages.py tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

История/пояс/эффекты проверяются на синтетических данных. tzdata уже есть в
locked dependencies. Нет сетевых запросов/личного профиля/новых миграций.
Новый модуль пока не используется desktop; описание SYNC_TRANSITIONS.md.

## Проверки снимков sync — T41b2b2

`.venv/bin/pytest -q tests/test_sync_pages.py tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

Без сети/аккаунтов/личного профиля; три примера в tests/fixtures/sync_pages/v1.
SYNC_PAGES.md описывает пределы staging и отсутствие применения в БД.
Новых зависимостей/миграций/команд отправки нет.

## Проверки операций sync — T41b2b1

`.venv/bin/pytest -q tests/test_sync_operations.py tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

Синтетические записи/временные базы; нет сервера/сети/аккаунтов. Контракт —
SYNC_OPERATIONS.md, примеры — tests/fixtures/sync_operations/v1. Локальное
приложение пока не создаёт эти операции. Новых зависимостей/миграций нет.

## Контракт регулярных задач — T41b2a

`.venv/bin/pytest -q tests/test_sync_codec.py tests/test_sync_recurrence.py tests/test_recurrence.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py -k 'not gui'`

Синтетические данные/временные базы, без сети/профиля. Детали — SYNC_ENTITIES.md.
Два дополнительных вектора regular/stopped_regular в fixtures/sync/v1.
Приложение пока не экспортирует эти записи; схема/зависимости прежние.

## Регулярные задачи — RPT01

Создание/изменение задачи → «Регулярная задача» → N дней и первый день
ГГГГ-ММ-ДД. Управление, включая будущие: «Параметры → Регулярные задачи».
Для остановки снять флажок и сохранить. Tasks SQLite автоматически мигрирует
в v14; сад остаётся v7, dependencies прежние. Старая версия приложения может
отказаться открывать v14 — для возврата используйте отдельную прежнюю копию.
Проверки: `.venv/bin/pytest -q tests/test_recurrence.py tests/test_sqlite_store.py tests/test_profile_backup.py tests/test_backup.py tests/test_task_completion.py`.
Native: `RITM_UI_PLATFORM=xcb .venv/bin/pytest -q tests/test_recurrence.py::test_regular_tasks_gui_and_restart`.
Все проверки на временных профилях. Расписания локальные до расширения sync.

## Независимая навигация — UI01

«Параметры» → «Вид»: тема, «Расположение панели» (слева/сверху), масштаб.
Три выбора сохраняются в appearance.json; смена темы или Ctrl++/− не сбрасывает
панель. Узкое окно временно использует верхнюю навигацию без изменения файла.
Проверки: `.venv/bin/pytest -q tests/test_appearance.py tests/test_dusk.py`.
Native Linux: `RITM_UI_PLATFORM=xcb .venv/bin/pytest -q 'tests/test_appearance.py::test_qml_appearance[theme-and-restart]'`.
Обе команды используют временный профиль. Новых зависимостей нет.


## Чистые проверки синхронизации — T41b1

`.venv/bin/pytest -q tests/test_sync_codec.py tests/test_task_weights.py tests/test_task_completion.py tests/test_calendar_blocks.py`

Не требуют сервера/учётной записи и не читают пользовательский профиль.
Описание формата — [SYNC_ENTITIES.md](SYNC_ENTITIES.md).

## Локальная Ollama — T40d

Адаптер реализован на стандартной библиотеке Python, отдельные зависимости
не нужны. Ничего не устанавливает/не запускает автоматически. Панель доступна
в «Помощнике» → «Подключения ИИ» → «Локальная модель (Ollama)».
Запуск «Ритма» прежний; Ollama/модель пользователь устанавливает отдельно.
GUI-проверка: `.venv/bin/pytest -q tests/test_ollama_ui.py`; native Linux —
`RITM_UI_PLATFORM=xcb .venv/bin/pytest -q tests/test_ollama_ui.py`. Проверки: `.venv/bin/pytest -q tests/test_ollama.py tests/test_ollama_http.py`.
Второй файл поднимает временный loopback-сервер; не требует установленной
Ollama и не отправляет запросы настоящей модели. Детали — OLLAMA.md.

## Необязательный Copilot — T40b

Для обычного запуска с подключением: `uv run --locked --extra copilot ritm`.
В «Помощнике» раскрыть «Подключения ИИ», выбрать GitHub Copilot, войти,
выбрать модель и отдельно активировать подключение. Подробности COPILOT.md.
Новые тесты: `tests/test_copilot_account.py`, `tests/test_copilot_ui.py`;
native GUI: `RITM_UI_PLATFORM=xcb uv run --locked --no-sync pytest -q tests/test_copilot_ui.py`.
Тесты используют временный профиль и fake-аккаунт; не вызывают настоящий вход.

### Первоначальная установка SDK — T40b1

Установка/проверки и ограничения описаны в COPILOT.md. Extra `copilot`
закрепляет официальный SDK 0.1.32 и bundled CLI, не добавляя его в обязательные
зависимости desktop. `uv sync --locked --extra copilot --offline` проверена
с загруженным кешем; она убирает невыбранные группы. Чтобы сохранить средства
упаковки, добавить `--group packaging`. Сам SDK/CLI при запуске «Ритма» автоматически
не вызывается: проверка/вход и выбор подключения доступны в T40b2. Тест SDK подменяет JSON-RPC и не запускает
бинарный процесс/настоящий аккаунт.

## Экспорт сада — T39e3

```bash
uv run --locked --no-sync pytest -q tests/test_garden_export.py
RITM_UI_PLATFORM=xcb uv run --locked --no-sync pytest -q tests/test_garden_export.py::test_garden_export_gui
```

PNG/HTML формируются в worker без зависимостей сверх PySide6. Новая проверка
SaveFile работает с временным профилем/папкой и Qt Quick picker, не со
системным GTK/Windows-диалогом. При искусственном переводе даты тест ждёт
обычное обновление календарного дня до проверки следующего действия.
Формат/пользовательские шаги — GARDEN_EXPORT.md.
API выбора/суффикса/подтверждения замены —
[Qt FileDialog](https://doc.qt.io/qt-6/qml-qtquick-dialogs-filedialog.html).

Офлайн-wheel собран через uv с существующим локальным кешем; новая реализация
экспорта и QML побайтно сверены с пакетом. Извлечённый wheel проверен из
/tmp/ritm-t39e3-wheel-final, включая экспорт обоих форматов и встроенную
графику. Это проверка Python-пакета; standalone/Nuitka не пересобирались.

## Проверка просмотра архива T39e2b

```bash
uv run --locked --no-sync pytest -q tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py tests/test_focus_stability.py
RITM_UI_PLATFORM=xcb uv run --locked --no-sync pytest -q tests/test_garden_archive_ui.py
```

Новый сценарий использует синтетические участки/кошелёк, временный профиль
и фиксированные часы. Проверяет осмотр/ограничения команд, 20 отметок,
клавиатуру, повторный процесс, restore, отключение и масштаб 100/150%.
Для просмотра в приложении включить учёт сада и открыть «Архив» или
«Избранное»; в узком окне выбрать раздел из списка. Экспорт HTML/PNG готов в T39e3.

## Проверка автоматической смены месяца T39e2a

```bash
uv run --locked --no-sync pytest -q tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py tests/test_focus_stability.py
RITM_UI_PLATFORM=xcb uv run --locked --no-sync pytest -q tests/test_garden_month.py::test_month_rollover_worker_and_editor_gui
```

Фиксированные часы/временные профили, платные запросы и настоящие аккаунты не
используются. Новый тест проверяет смену месяца без фокуса, очистку размещения,
отказ старой команды, интервал timer 60/5 секунд и выключенный промежуток.

## Проверка хранения архива T39e1b

```bash
uv run --locked --no-sync pytest -q tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py
```

Все профили временные, внешние сервисы не используются. Схема сада теперь v7;
миграция существующей базы выполняется автоматически без смены месяца.
Ротация из worker подключена в T39e2a, просмотр/избранное — T39e2b.

## Проверка модели месячного архива T39e1a

```bash
uv run --locked --no-sync pytest -q tests/test_garden_archive.py tests/test_garden.py tests/test_garden_rewards.py tests/test_garden_achievements.py
```

Это проверка чистой модели/временных тестовых хранилищ без личного профиля и сети.
Команда первоначального шага проверена и после подключения хранилища.
Текущий контракт модели/миграции описан в `GARDEN_ARCHIVE.md`.

## Gmail — T37a–T37c2

В помощнике появилась кнопка «Источники — Gmail». Импорт собственной конфигурации Google Desktop app, вход в браузере, явное восстановление/удаление подключения, фильтр и ручной предпросмотр непрочитанных писем. Настоящий аккаунт ещё не проверен. Регистрация Google Cloud не выполнялась; последовательность использования/границы — GMAIL.md. Новых зависимостей и файлов профиля нет, секреты только защищённо либо в памяти. T37c1/T37c2 добавляют предложения из одного выбранного письма: отдельное согласие на передачу выбранной модели, редактор, предпросмотр и подтверждение записи. Ссылки источника доступны в задаче/редакторе календаря; подробности MAIL_PROPOSALS.md. SQLite теперь v12; профили v1–v11 мигрируют при открытии, детали MAIL_PROPOSALS.md. Личный профиль агент не открывал. Письма не отмечаются прочитанными.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_gmail.py tests/test_google_auth.py -q
RITM_UI_PLATFORM=xcb UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_google_auth.py::test_gmail_source_gui -q
```

Первая команда использует только подмены сервиса/HTTP и локальный callback, требует доступного loopback. Вторая — программный сценарий настоящего X11 с подменным Google. Скачанный Google JSON хранить вне репозитория; аккаунты, письма и токены не добавлять в чат/историю/backup/коммиты. Публичная поставка, реальная авторизация и чтение отдельно согласуются.

На 13 ноября 2026 года T01–T22, T12a и T17a завершены: из исходников доступны задачи, фильтры, корзина и календарь недели/месяца с созданием, переносом и изменением блоков и самостоятельных событий. Самостоятельная Linux-поставка пока остаётся на T02 со стартовым окном; она не содержит текущих функций.

## Уже установлено на текущем компьютере

Проверено из текущей сессии: Linux Mint 22.3, x86_64, Cinnamon/X11; Python 3.12.3; Git; uv; GCC/G++; make. Стандартный модуль `sqlite3` доступен (SQLite 3.45.1).

В `.venv` установлены PySide6 6.12.0, pytest 9.2.0 и Ruff 0.17.4; группа упаковки добавляет Nuitka 4.2.2, ordered-set 4.1.0, zstandard 0.25.0 и Linux patchelf 0.19.3.0. Версии фиксируются в `uv.lock`. Системный Python не изменён. Для компиляции используются имеющиеся GCC 13, readelf и заголовки Python 3.12.

## Воспроизведение окружения

Из каталога репозитория выполнить `uv sync --locked`. Требуется Python 3.12; `.python-version` задаёт эту ветку. PySide6 — зависимость приложения, pytest и Ruff — группа разработки, устанавливаемая по умолчанию. `.venv` создаётся локально и исключена из Git.

При появлении моделей настроить проверку аннотаций типов с учётом Qt-привязок. Инструменты упаковки устанавливать при T02 отдельно от обычных runtime-зависимостей и фиксировать рабочую конфигурацию.

Системный Python не заменять. Отдельная установка полного Qt SDK обычно не требуется: PySide6 wheels включают библиотеки Qt. SQLite — встроенная локальная библиотека; сервер базы данных устанавливать не нужно. Qt Creator или редактор с поддержкой QML необязателен для командного запуска.

С 21 ноября runtime-зависимость `tzdata` входит в lock: Python использует её,
если в ОС отсутствует база IANA (обычный случай на Windows). После обновления
исходников обязательно выполнить `uv sync --locked`, затем `uv run --locked ritm`.
Одного копирования изменённых Python-файлов недостаточно. Пакет не требует сети
во время работы сада. Для самостоятельной поставки необходимо пересобрать
приложение с обновлёнными зависимостями; Windows-сборка отдельно не проверена.

`tasks.sqlite3` создаётся автоматически при запуске, а `garden.sqlite3` — при
первом включении «Учитывать работу для сада», в той же папке профиля.
Создавать файл вручную не нужно. Если сад уже использовался, исчезнувшая или
повреждённая база не заменяется пустой: требуется восстановление парной копии.

Источник: [Qt for Python: Getting Started](https://doc.qt.io/qtforpython-6/gettingstarted.html).

## Запуск при разработке

Проверенные команды:

```sh
uv sync --locked
uv run ritm
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run pyside6-qmllint src/ritm/qml/Main.qml src/ritm/qml/CalendarPane.qml src/ritm/qml/DayTimeline.qml src/ritm/qml/StatisticsPane.qml src/ritm/qml/Appearance.qml src/ritm/qml/AssistantDialog.qml src/ritm/qml/ConnectionPane.qml src/ritm/qml/PlanningDialog.qml src/ritm/qml/SkillPane.qml src/ritm/qml/CompanionWindow.qml src/ritm/qml/DateTimeField.qml
```

Диагностика: `uv run ritm --smoke-test` открывает и закрывает окно автоматически; `uv run ritm --version` выводит версию. Альтернативный запуск: `uv run python -m ritm`.

Из другого каталога: `uv run --project /полный/путь/к/Project-Ritm --locked ritm`. В T01 реальная команда проверена из `/tmp`; оба entrypoint дополнительно проверены тестами из папки с пробелом и кириллицей.

В среде без экрана автотесты используют Qt offscreen и временные XDG-каталоги. Реальный рабочий стол проверять отдельно. Если ограниченная среда агента не даёт доступа к X11, это не означает отсутствия библиотек: проверить реальный запуск в разрешённой пользовательской сессии.

Обычный цикл: изменить Python/QML → выполнить подходящие проверки → запустить интерфейс → сохранить результат. Релизная компиляция при каждом изменении не требуется.

QML загружается относительно пакета, а не текущего каталога. С T08 обычный запуск пишет в Qt AppDataLocation: на проверенном Linux это `~/.local/share/ProjectRitm/Ritm/tasks.sqlite3`. Исходники и папка поставки данных не содержат.

Отдельный набор для разработки/ручной проверки:

```sh
uv run --locked ritm --profile /tmp/ritm-demo-profile
```

Указанная папка создаётся при первом запуске, следующие запуски с тем же --profile открывают тот же набор. Без --profile обычный запуск использует личный профиль; --smoke-test использует автоматически очищаемую временную папку. Автотесты всегда задают временные папки. Крестик скрывает окно в доступный трей, сохраняя фокусировку. «Приложение» → «Выйти из приложения» или меню трея предлагают завершить активную сессию и выйти. Без трея крестик выполняет выход с тем же подтверждением. Ctrl+C и SIGTERM завершают процесс, а восстановление открытой сессии доступно при следующем запуске.

В интерфейсе: «+ Задача» → название, описание, необязательные сложность/минуты/дедлайн → «Сохранить». Пункты добавляются в карточке, переименовываются через «⋯»; веса меняются кнопкой «Веса». Срок вводится как ДД.ММ.ГГГГ ЧЧ:ММ в местном времени. Пустое поле означает отсутствие срока. Отмена формы не сохраняет.

С T09 поиск проверяет название, описание и шаги; фильтры «Активные», «Выполненные», «Все задачи» сочетаются с категорией. Категорию можно выбрать или ввести новую в форме задачи. Просроченные выделены текстом и цветом; группы обновляются автоматически без уведомлений.

«Удалить» в карточке и «×» у обоих уровней открывают подтверждение переноса в корзину. Через «Корзина» → «Восстановить» можно вернуть удалённое и после перезапуска. Если родитель тоже удалён, сначала восстановите его. Если состав/веса задачи менялись, возвращаемый шаг получает новую автоматическую долю; остальные изменения сохраняются. Для окончательной очистки отметьте записи в корзине, нажмите «Удалить выбранное» и подтвердите. Если отдельно удалённые пункты относятся к выбранной задаче, отметьте их тоже.

На узком окне карточка занимает основную область; «К списку» возвращает поиск, фильтры и корзину. При открытии существующего профиля v1–v11 новая версия переводит схему в v12 одной транзакцией: сохраняет задачи/корзину, добавляет недостающие таблицы календаря и поддержку событий без задачи, сохраняя существующие блоки. Метаданные остаются в tasks.sqlite3. Копии файлов создаются в подпапке attachments при добавлении вложений. Старую версию программы с профилем v12 не использовать; текущую разработку запускать заново через uv.

Проверка полного QML-сценария (программные клики Qt, временная база и новый процесс):

```sh
uv run --locked pytest tests/test_task_ui.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_task_ui.py::test_qml_task_scenario_and_restart -q
```

Первая команда использует offscreen; вторая требует настоящую X11-сессию. Кадры остаются в pytest-временной папке; осмотренные изображения T08 скопированы в игнорируемую `artifacts/t08/`.

T09, включая удаление и новый процесс восстановления:

```sh
uv run --locked pytest tests/test_task_navigation.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_task_navigation.py::test_navigation_qml_scenario_and_trash_restart -q
```

Сценарии используют Qt Quick software renderer; на X11 это настоящий backend xcb. Тест ожидает ответ оконного менеджера при изменении размера. Осмотренные кадры T09 — в игнорируемой `artifacts/t09/`.

`uv build --wheel` проверен: `dist/project_ritm-0.1.0-py3-none-any.whl` содержит Main.qml. Это Python-пакет, не самостоятельная программа для компьютера без Python.

Источник: [uv: Working on projects](https://docs.astral.sh/uv/guides/projects/).

## Самостоятельная Linux-сборка

Используются `pyside6-deploy`, Nuitka и явный режим standalone. Зависимости упаковки устанавливаются отдельно:

```sh
uv sync --locked --group packaging
uv run --locked --group packaging python scripts/build_linux.py
```

Команда работает из любого текущего каталога при указании полного пути к скрипту и проекта через `uv --project`. Она создаёт рабочую копию `pysidedeploy.spec` в `build/`, поэтому автоматически найденные абсолютные пути не загрязняют отслеживаемую конфигурацию. Установкой пакетов управляет uv; deploy запускается с `--no-install`.

Результат: папка с исполняемым файлом, Python runtime, Qt-библиотеками/плагинами, QML, изображениями и прочими зависимостями. На другом компьютере распространяется вся папка, а не один исполняемый файл из неё. Отдельный установленный Python пользователю не нужен, но остаются требования к ОС, архитектуре и системным библиотекам.

Nuitka компилирует Python-код, сохраняя зависимость от среды выполнения Python/libpython. Это не превращает всё приложение в программу без Python runtime.

Точка входа упаковки — `src/main.py`, вызывающая тот же `ritm.app:main`. QML включается в `ritm/qml`, относительно пути скомпилированного модуля. Версия хранится в `ritm.__version__`; Hatchling получает метаданные из этого же источника. Исполняемая программа не зависит от наличия метаданных установленного Python-пакета.

После успешной сборки:

- `dist/ritm-linux-x86_64/ritm.bin` — исполняемый файл;
- `dist/ritm-linux-x86_64/` — вся поставляемая папка;
- `dist/ritm-0.1.0-linux-x86_64.tar.gz` — архив этой папки;
- одноимённый `.tar.gz.sha256` — контрольная сумма;
- `build/compilation-report.xml` — локальный отчёт Nuitka.

Версия и архитектура в именах архива определяются скриптом. Папки build/dist/src/deployment исключены из Git. Скрипт проверяет запуск до замены предыдущего результата; окончательную переносимость дополнительно проверяет отдельная команда ниже.

Запуск пользователем из папки программы:

```sh
./ritm.bin
```

Папка передаётся целиком. Python, uv, Qt SDK и Docker конечному пользователю не нужны. Остаются системные графические библиотеки и совместимая Linux-система; Windows требует своей сборки.

### Проверка переноса и чистого окружения

```sh
uv run --locked --group packaging python scripts/check_linux_build.py --relocation-only
uv run --locked --group packaging python scripts/check_linux_build.py --build-image
```

Первая команда проверяет настоящую копию программы в папке с кириллицей и пробелом, версию и загрузку QML. Вторая дополнительно создаёт тестовый Ubuntu 24.04-образ и запускает бинарный файл без установленного Python, исходников и сети, от непривилегированного пользователя с read-only поставкой. Docker используется только для разработческой проверки. С `--directory` можно проверить папку, извлечённую из архива.

Системные библиотеки тестового стенда перечислены в `packaging/linux/Dockerfile.smoke`, включая выявленную зависимость QtNetwork от `libgssapi-krb5-2`. Этот контейнер проверяет offscreen-запуск. Настоящий X11/Wayland проверяется отдельно; наличие Qt-плагина не доказывает поддержку всего рабочего окружения.

### Особенности среды сборки

Nuitka 4.1.1 воспроизводимо завершала бинарный файл с SIGABRT при кириллице в пути до входа в приложение. Проверка переноса добавлена до изменения инструмента; используется ветка Nuitka 4.2 с зафиксированной версией в lock-файле.

На 4.2.2 проверка прошла, включая реальный X11 после распаковки в кириллическую папку и отдельный контейнер без Python. Архив текущей сборки — 93 383 160 байт (около 89 МиБ), распакованная папка — около 288 МиБ. Размер и контрольная сумма меняются при пересборке; актуальный SHA256 записывается рядом с архивом. Эти результаты не подтверждают запуск на всех Linux-дистрибутивах.

В ограниченной среде агента служебный `ldd` вызывал 32-битный загрузчик, заблокированный с SIGSYS. Такая сборка останавливается и повторяется с разрешённым доступом к средствам сборки; система и код Nuitka вручную не изменяются. При обычном локальном запуске из пользовательского терминала эта особенность ограниченной среды не применяется.

Предупреждения deploy об отсутствии необязательного `.pyproject`, повторном включении Main.qml и неиспользуемой Linux-иконке в standalone-режиме сами по себе не означают успешную или неудачную сборку: результат проверяется реальным запуском. `uv build` создаёт Python-дистрибутив и не заменяет standalone.

В Linux для упаковки могут потребоваться readelf, patchelf, заголовки Python и компилятор. Часть устанавливается инструментами в окружение; необходимость системных пакетов проверять по фактической диагностике. При Windows-сборке проверить поддерживаемый компилятор и средства анализа DLL. Вручную заранее устанавливать полный набор SDK на Linux не требуется.

Источники: [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html), [Nuitka: User Manual](https://nuitka.net/user-documentation/user-manual.html).

## Форматы выпуска

Текущий артефакт — standalone-папка Linux в архиве. Позднее можно выбрать удобную оболочку: например, AppImage для Linux и установщик/portable-папку для Windows. Выбор формата сам по себе не является доказательством переносимости.

Сборки готовить отдельно в соответствующей ОС и для целевой архитектуры: Linux-артефакт не заменяет Windows-артефакт. Сначала проверить минимальную упаковку, потом полный состав. Зависимости Linux могут требовать сборки на достаточно старой поддерживаемой базе; обещание «на любом Linux» не давать.

## Проверка релиза

- Запустить в чистом поддерживаемом окружении без средств разработки и исходников.
- Проверить ресурсы, Qt-плагины и запись данных в пользовательский профиль.
- Пройти сценарии TESTING, включая вложения и восстановление копии.
- Зафиксировать точную ОС/архитектуру, формат, версию, ограничения и контрольную сумму артефакта.
- Собственный код: MIT, Copyright (c) 2026 Slava-silang (подтверждено 30 ноября). LICENSE включается в подготовленный набор и Linux-поставку. Перед публичным распространением проверить требования реально используемых зависимостей; их лицензии действуют отдельно. Публикация согласуется отдельно.

API-ключ поставляется самим пользователем в настройках. Без ключа локальные задачи, календарь, таймер и обычные реакции компаньона работают.

## Проверка данных календаря T10

```sh
uv run --locked pytest tests/test_calendar_blocks.py -q
```

WorkBlock и CalendarService доступны как Python-модель/сценарии; с T11 календарь и создание блоков доступны через окно. Тесты используют только временные базы, отдельный процесс и системные правила часовых поясов (zoneinfo). Созданные блоки хранятся в общей SQLite, а не в отдельном файле. Перед самостоятельным выпуском приложение потребуется пересобрать; текущий архив остаётся на T02.

## Календарь T11

Откройте вкладку «Календарь». По умолчанию показана неделя; кнопки «Месяц», стрелки и «Сегодня» меняют период. Нажатие числа выбирает день, его события перечислены под сеткой. «+ Блок» открывает форму задачи/начала/окончания; кнопка в карточке заранее выбирает её задачу. Для интервала через полночь укажите следующую дату окончания. Пересечения и превышение срока сохраняются с предупреждением; отмена не записывает данные. Событие открывает соответствующую карточку задачи.

```sh
uv run --locked pytest tests/test_calendar_ui.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_calendar_ui.py::test_calendar_qml_and_restart -q
```

Сценарии создают временные профили и проверяют новый процесс приложения. Осмотренные кадры — artifacts/t11/. На T11 мышиный перенос и изменение длительности ещё относятся к T12. Схема остаётся v3, новые внешние файлы не добавляются.

`uv build --wheel --offline` проверен: Main.qml, CalendarPane.qml и Python-модули присутствуют. Извлечённый пакет успешно запущен из другой рабочей папки с имеющимся окружением Qt. Это не standalone; текущий самостоятельный архив всё ещё T02. Конфигурация pyside6-deploy перечисляет оба QML-файла для будущей пересборки.

## Перенос и растягивание T12

Ручка ↔ на карточке блока переносит его на другой день. Ниже сетки расположена шкала выбранного дня: перетащите тело блока вверх/вниз, а нижний край — для изменения длительности (шаг 15 минут). У ночного блока используйте день начала для сдвига на шкале и день окончания для растягивания. Кнопка ⋯ открывает точную форму. Escape отменяет жест; ошибка возвращает прежнее положение. При конфликте с изменением в другом окне обновите календарь и повторите.

```sh
uv run --locked pytest tests/test_calendar_drag.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_calendar_drag.py::test_pointer_gui_changes_and_failure_rollback -q
```

Проверены три QML через qmllint и включение в wheel; извлечённый пакет запускается из другой папки. Кадры native-проверки — artifacts/t12/. Полная самостоятельная сборка не обновлялась: запускайте текущую версию через `uv run ritm`.

## Самостоятельные события T12a

В календаре нажмите «+ В расписание», выберите «Событие», введите название и начало/окончание. Создание работает и без задач. Клик по фиолетовому событию открывает редактирование; ручка ↔ и дневная шкала работают как для блоков задач. Событие не входит в плановое время задачи. Все записи находятся в прежнем tasks.sqlite3, дополнительных файлов данных нет.

Проверка: `uv run --locked pytest tests/test_calendar_events.py`. Для реального X11-сценария добавьте `RITM_UI_PLATFORM=xcb`. Проверки создают временные профили; осмотренные кадры — artifacts/t12a/.

## Фокус-сессии T13

Из карточки задачи нажмите «Начать фокус». Пустое поле запускает секундомер, целое положительное число минут задаёт план. Пауза и завершение доступны также из календаря. После завершения открывайте «История фокуса» в карточке. После сна компьютера или блокировки Cinnamon сессию нужно продолжить вручную. При закрытии окна с текущей сессией выберите «Остаться» или «Завершить и выйти».

Проверка с временными профилями: `uv run --locked pytest tests/test_focus.py`. Для сценария в реальном X11 добавьте `RITM_UI_PLATFORM=xcb`.

В «Истории фокуса» кнопка «+ Запись вручную» добавляет прошедший интервал, а «Исправить» меняет его длительность в формате ЧЧ:ММ:СС. При восстановлении можно ввести окончание или подтвердить последнюю сохранённую отметку.

## Статистика T16

Откройте вкладку «Статистика» и выберите неделю стрелками. Кнопка «Эта неделя» возвращает текущий период. Шкала прогресса использует задачи с дедлайнами этой недели, а счётчик завершений использует даты завершения. Для задач, завершённых до обновления, отображается отдельный счётчик без даты. Время фокуса показано по завершённым сессиям.

Проверка с временным профилем — `uv run --locked pytest tests/test_weekly_statistics.py`.

## Вложения T17

В карточке главной задачи нажмите «Вложения», возле подзадачи или пункта — «Файлы». Кнопка «+ Файл» копирует выбранный локальный файл в профиль. «Открыть» передаёт копию внешней программе по умолчанию. На Linux стандартный каталог копий — `~/.local/share/ProjectRitm/Ritm/attachments`, при `--profile` — подпапка attachments указанного профиля.

Проверка с временным профилем — `uv run --locked pytest tests/test_attachments.py`.

Во вкладке «Материалы» кнопка «+ Материал» добавляет файл в общую библиотеку. В диалоге вложений кнопка «Из материалов» показывает доступные файлы. Выберите файл и нажмите «Прикрепить». Для нескольких задач используется одна копия в профиле.

## Резервные копии T19

Нажмите «Копии» → «Создать копию» для ручного архива. В «Выбрать папку» можно указать другое место. По умолчанию используется подпапка backups профиля. При первом запуске за локальный день создаётся автоматическая копия. В выбранной папке хранятся семь последних автоматических копий этого профиля.

«Восстановить…» проверяет выбранный ZIP и показывает дату. Кнопка «Заменить данные» применяет архив к текущему профилю. Для проверки восстановления используйте отдельный `--profile`. Диагностический `--smoke-test` пропускает автоматическое копирование.

Проверка — `uv run --locked pytest tests/test_backup.py`.

## Оформление T20

Нажмите «Вид», выберите тему и масштаб, затем «Применить». Значение «Тёмная» включает «Графит». «Как в системе» включает его при тёмном оформлении ОС. Боковая панель переходит в верхнюю навигацию, когда рабочей области не хватает ширины или высоты. Настройки сохраняются в appearance.json выбранного профиля. Клавиатурные действия перечислены в диалоге, основные — Ctrl+N, Ctrl+F и Ctrl+1…4.

Цветовые роли и радиусы тёмной темы находятся в Appearance.qml. Main.qml использует общую навигацию, а компоненты RitmButton, RitmCheckBox, RitmSpinBox, RitmTextField, RitmTextArea, RitmComboBox и RitmDialog применяют оформление к стандартным элементам Qt Quick Controls. RitmDialogFooter задаёт масштабируемые отступы и перенос действий в диалогах.

Проверка — `uv run --locked pytest tests/test_appearance.py tests/test_weekly_statistics.py`.


## T21 — трей и автозапуск

«Приложение» открывает настройки запуска и команду выхода. Автозапуск выключен по умолчанию. Изменения применяются отдельной кнопкой; закрытие настроек без применения ничего не записывает. Можно выбрать обычный или скрытый старт. При недоступном трее скрытый старт показывает окно; исчезновение трея возвращает скрытое окно в течение секунды. В главном окне показано объяснение поведения без трея. Ctrl+C/SIGTERM сохраняют прежний путь завершения процесса и последующего восстановления открытой сессии.

Linux-адаптер создаёт только после включения пользовательский `$XDG_CONFIG_HOME/autostart/project-ritm-<хеш профиля>.desktop` (обычно `~/.config/autostart/`). Отключение удаляет этот файл; разные профили имеют разные имена. Файл содержит команду, путь профиля и режим запуска; в резервную копию данных не входит. Запись атомарная и идёт вне UI-потока. Команда использует `/usr/bin/env --`, без shell. При разработке запускается Python именно текущего окружения с `-m ritm`; в Nuitka — исполняемый файл поставки. После переноса исходников/окружения или поставки выключите и включите автозапуск заново. Файлы в системных каталогах не создаются.

`uv run --locked ritm --profile /tmp/ritm-demo-profile --start-hidden` позволяет отдельно проверить скрытый запуск. При уже открытом профиле второй процесс отказывается открывать ту же базу. Видимость и настройки будущего компаньона относятся к T28–T29. Windows-автозапуск ещё не реализован; Wayland не проверен. Выпуск T02 не пересобирался; Widgets и DBus добавлены в конфигурацию будущей сборки T30.

Проверки: `uv run --locked pytest tests/test_desktop.py -q`. Автотесты изменяют автозапуск только во временной папке. Реальная проверка X11: `QT_QPA_PLATFORM=xcb QT_QUICK_BACKEND=software uv run --locked python tests/ui_desktop_scenario.py /tmp/ritm-desktop-new-profile native` (новая папка на каждый запуск).


## T22 — проверяемые черновики помощника

Обычный запуск из исходников показывает «Помощник (тест)». Это локальный шаблон, а не подключённая модель. Запрос и выбранная задача никуда не отправляются, учётные данные не требуются. Для новой задачи введите описание, получите черновик, при необходимости нажмите «Изменить черновик», исправьте поля/подзадачи/веса и нажмите «Проверить изменения». Только «Подтвердить и сохранить» записывает задачу. Веса вводятся по порядку всех подзадач первого уровня через точку с запятой, пустое поле возвращает автоматическое распределение. Дедлайн — ДД.ММ.ГГГГ ЧЧ:ММ в местном времени.

Второй режим предлагает новые подзадачи к выбранной работе. Он сохраняет существующие пункты, их UUID, выполнение и поля главной задачи; новые ветки добавляются через обычные правила прогресса. Предпросмотр показывает итоговые веса всего первого уровня. Изменение исходной задачи после запроса требует нового черновика. Отклонённый, отменённый или запоздавший ответ ничего не записывает. Окно немодальное; его можно закрыть для отмены запроса.

SQLite v10 добавляет applied_proposals: ID черновика, хеш результата и ID задачи без текста запроса/ответа. Запись дерева и квитанции выполняется одной транзакцией. Повтор не создаёт задачу снова, включая повтор после её удаления. Квитанции входят в новые резервные копии; архивы v9 проверяются по точной старой схеме и мигрируются только во временной папке восстановления. Черновики и запросы пока только в памяти; история и полноценный чат — T24. Вход через аккаунт — T23.

Проверки T22: `uv run --locked pytest tests/test_assistant_drafts.py -q`; настоящий X11: `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_assistant_drafts.py::test_assistant_gui_and_cancelled_late_response -q`. Тесты используют временные профили и подменные адаптеры. Самостоятельная поставка пока T02, AssistantDialog.qml добавлен в конфигурацию будущей пересборки.


## T23 — подключение по аккаунту (ожидает реальной проверки)

Добавлены зафиксированные keyring 25.7.0, PyJWT 2.15.1, cryptography 50.0.2 и их зависимости. Окружение обновлено через `uv add`; воспроизведение — `uv sync --locked`. Системный Python не изменён.

Порядок входа, отдельное согласие на тест и ограничения описаны в [CHATGPT_CONNECTION.md](CHATGPT_CONNECTION.md). На старте приложение не читает токены и не выполняет сетевые запросы. Секреты — Secret Service либо память; в профиле появляется только несекретная регистрация после начала входа. SQLite v10 не менялась. Новая панель включена в pysidedeploy.spec, но самостоятельная сборка пока T02.

`uv run --locked pytest tests/test_chatgpt.py -q` проверяет подменный OAuth и реальный loopback 127.0.0.1; среда должна разрешать локальные сокеты. Для X11: `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_chatgpt.py::test_connection_gui_with_fake_account -q`. Системный браузер и реальные аккаунты в этих проверках не используются. В T23 финальная живая проверка ещё не выполнена.


## T26 — материалы для помощника

Выполнен раньше окна чата T24 по запросу пользователя. Откройте задачу, затем «Помощник» и отметьте нужные файлы. В списке видны вложения главной задачи/обоих уровней и файлы из «Материалов». Связанный материал не дублируется. Список «К отправке» показывает имена до нажатия кнопки запроса; по умолчанию ничего не отмечено. В режиме создания новой задачи можно использовать материалы той задачи, которая выбрана в основном окне. Для обновления после загрузки файла нажмите «Обновить список файлов».

Для добавления подзадач выберите соответствующий режим, отметьте файл, опишите запрос и отправьте. При активном ChatGPT передаются запрос, выбранная задача и тексты отмеченных файлов; локальный шаблон остаётся тестовым и не понимает содержимое. Подзадачи просматриваются/редактируются в черновике и записываются только после подтверждения. Закрытие окна/смена задачи сбрасывает выбор файлов.

Поддержаны .txt, .md/.markdown и PDF с текстовым слоем. Кодировки текста: UTF-8/BOM, UTF-16 с BOM, Windows-1251. Изображения/сканы, DOCX и OCR пока не поддержаны. Лимиты: до 5 файлов, каждый до 8 МиБ, PDF до 100 страниц, суммарный текст до 60 000 символов. Превышение отклоняется явно, текст не обрезается молча. Для большой книги подготовьте нужный фрагмент. При пропаже копии, защите PDF паролем или ошибке чтения запрос к модели не начинается.

Добавлен pypdf 7.0.1, версия в uv.lock. Чтение выполняется локально в отдельном процессе с отменой и таймаутом 25 с на файл; на Linux процесс парсера ограничен 512 МиБ адресного пространства. Служебный --extract-text завершает чтение до создания GUI/профиля; обычному пользователю этот параметр не нужен. В профиль не добавляется кеш извлечённого текста, SQLite v10 не менялась.

Проверки: `uv run --locked pytest tests/test_file_context.py -q`; X11: `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_file_context.py::test_file_selection_gui_sends_only_checked_pdf -q`. Профили временные, запросы подменены. Самостоятельная поставка остаётся T02; ветка чтения в Nuitka и Windows требуют проверки при упаковке T30/T32.


## T24 — чат и история

В окне помощника можно отправить запрос, проверить предложение и нажать «Уточнить предложение», чтобы продолжить обсуждение. Проверенные ручные правки текущего черновика учитываются при следующем уточнении. «Новый диалог» сбрасывает обсуждение без удаления сохранённой истории. Изменение задачи/режима/подключения/модели также отделяет контекст. Настоящая модель остаётся только выбранным подключением; локальный шаблон не понимает пожелания как нейросеть.

Текущий диалог виден сразу; «Показать также прошлые диалоги» открывает до 100 последних локальных сообщений. «Продолжить этот диалог» восстанавливает контекст явно, только при совпадении режима, выбранной задачи для разбиения, подключения и модели. После перезапуска история не отправляется автоматически. Приложение использует до четырёх последних завершённых обменов (120 000 символов), счётчик показывает число сообщений в рабочем контексте. Вложения для повторного анализа нужно отметить заново. Прежние сообщения — для продолжения, не кнопка повторного сохранения старой задачи.

«Сохранять новые сообщения на этом устройстве» управляет будущими записями. При отключении чат остаётся в памяти, ранее сохранённые сообщения не удаляются. Повторное включение сохраняет только будущие сообщения. «Удалить историю…» с подтверждением очищает файл и обсуждение, включая активный запрос; задачи/вложения сохраняются. Поздний ответ не возвращает удалённую историю.

`chat-history.json` расположен в профиле рядом с SQLite, но хранится отдельно и не входит в архивы задач. Запись атомарная, файл 0600 на Linux, операции в отдельном рабочем потоке. В нём вопросы, проверенные предложения и статусы; нет токенов и исходного контекста файлов (ответ модели может содержать цитаты из материалов). При достижении 1 МиБ или 1000 записей прежние сообщения не удаляются, новые остаются в памяти с сообщением об ошибке сохранения. Повреждённый файл не перезаписывается автоматически. SQLite v10 не менялась. Полноценный менеджер нескольких аккаунтов не добавлялся; действует одна регистрация T23.

Проверки: `uv run --locked pytest tests/test_chat_history.py -q`; X11: `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_chat_history.py::test_chat_context_history_delete_and_restart_gui -q`. Все данные временные; реального API нет. Самостоятельная поставка T02 не обновлялась.


## T25 — рабочие часы и предложения расписания

Откройте «Календарь» → «Рабочие часы и помощник расписания». Включите нужные дни, задайте ЧЧ:ММ и сохраните часы. Для перерыва внутри дня используйте самостоятельное событие. Настройка сохраняется отдельно в working-hours.json рядом с tasks.sqlite3, не входит в копии задач; интерфейс не меняет привычные ручные блоки. При повреждении файла часы нужно явно сохранить заново.

Выберите задачу с ожидаемой длительностью, период в формате ГГГГ-ММ-ДД включительно (до 31 дня) и пожелания. Используется подключение, выбранное в обычном окне помощника: до входа — тестовое заполнение свободных интервалов без сети. Для ChatGPT перед отправкой показано, что уйдут выбранная задача, пожелания, часы и занятость без названий чужих задач/событий. Другие файлы и история не отправляются. Проверки разработки используют подменный адаптер.

Посмотрите нераспределённые минуты, отредактируйте начала/окончания блоков в местном формате ДД.ММ.ГГГГ ЧЧ:ММ и нажмите «Проверить все правки». Для повторяющегося часа можно добавить смещение +02:00; несуществующее время отклоняется. Можно убрать блок. «Подтвердить и добавить блоки» сохраняет весь набор один раз и обновляет календарь. Закрытие/отмена до сохранения не создаёт блоков. Просроченный снимок требует нового предложения. Нулевая оценка остатка или отсутствие свободных интервалов показываются без сетевого запроса.

Остаток равен ожидаемому времени минус все уже запланированные блоки задачи. Существующее расписание не перестраивается автоматически, фокус/прогресс не вычитаются. Дедлайн не меняется. Для недостатка времени доступны расширение периода, новые часы или ручное изменение оценки/срока в карточке. Черновик расписания/пожелания не сохраняются между запусками. Рабочие часы сохраняются.

Проверки: `uv run --locked pytest tests/test_planning.py -q`; для настоящего X11 — та же команда с `RITM_UI_PLATFORM=xcb`. Для QML к прежней команде qmllint добавлен src/ritm/qml/PlanningDialog.qml. Новых зависимостей и версии схемы нет. Самостоятельная поставка по-прежнему T02; обновление в T30. Windows/Wayland и реальное планирование через аккаунт не проверены.


## T27 — пользовательские текстовые навыки

В «Помощнике» и помощнике расписания есть общий раздел «Навык для следующего запроса». «+ Навык» открывает название, описание и инструкцию; сохраните, затем выберите его в списке. «Редактировать выбранный» показывает полный текст и позволяет менять сохранённую запись. Повторное сохранение не создаёт копию. «Без навыка» отключает дополнение. Выбор/правка выбранного навыка сбрасывает прежнее предложение/контекст; текст редактора при ошибке остаётся. Создание и редактирование работают без аккаунта и сети.

Например: название «Лабораторная», описание «Подготовка и проверка», инструкция «Разделяй работу на подготовку, решение и проверку. Формулируй короткие проверяемые пункты». С реальным подключением пожелания влияют на следующее предложение. Локальный тестовый помощник остаётся фиксированным шаблоном и не понимает произвольную инструкцию. Навык не добавляет инструменты или доступ к файлам; вложения по-прежнему выбираются отдельно. Во всех режимах результат проверяется и требует подтверждения.

Библиотека — skills.json в папке профиля рядом с tasks.sqlite3. Файл создаётся при первом сохранении, содержит только текстовые записи и ID, отдельно от базы/истории/копий задач. Ограничения: 100 записей/1 МиБ; имя 120, описание 1000, инструкция 12000 символов. В защищённое хранилище токенов он не попадает. При повреждении или отказе записи прежний файл сохраняется; исправьте библиотеку и нажмите «Обновить навыки». Устаревшую правку нужно открыть заново после обновления. Удаление и импорт навыков пока не добавлены.

После перезапуска библиотека остаётся, а навык нужно выбрать заново. История не получает исходную инструкцию как отдельное сообщение; название и отпечаток версии позволяют различать обсуждения. Чтобы продолжить старое обсуждение, выберите тот же навык с прежним содержимым. Изменение даже названия/описания выбранной записи начинает новое обсуждение. Старые сообщения без навыка сохраняют совместимость.

Проверки: `uv run --locked pytest tests/test_skills.py -q`, для X11 — та же команда с `RITM_UI_PLATFORM=xcb`. В qmllint включён SkillPane.qml. Новых зависимостей/миграций нет, текущая схема v10. Учётные данные, личные библиотеки и настоящая сеть в тестах не используются. Windows/Wayland и самостоятельная поставка остаются для последующих этапов.


## T28 — окно компаньона и временные ассеты

Картинки пользователя лежат в assets/pets: cat.jpg, dog.jpg и dragon.jpg. Оригиналы не изменены; при сборке wheel они включаются в ritm/assets/pets. Из исходников используется исходная папка, из установленного пакета — встроенные файлы. Финальные анимации/дизайн остаются будущей заменой; статичный JPG сохраняет свой белый фон. Фон самого окна и поля вокруг картинки прозрачны и пропускают клики. Для будущих прозрачных кадров предусмотрена маска по alpha, анимационный проигрыватель пока не добавлен.

Запустите `uv run ritm`, откройте «Компаньон», включите показ, выберите вид/размер и примените. По умолчанию персонаж выключен. Левой кнопкой перетаскивайте картинку, правой открывайте меню. «Начать фокус выбранной задачи» включает существующий секундомер; активная сессия переключается между работой/паузой. Если задача не выбрана/завершена или требуется восстановление, открывается главное окно. Удаление задачи и расчёты времени сохраняют прежние правила.

«Скрыть на 5 минут» временно убирает окно, «Вернуть после скрытия» возвращает сразу. «Выключить компаньона» и закрытие окна сохраняют выключенное состояние. Окно не должно появляться снова после выключения и не останавливает процесс само по себе. Выход через приложение/трей/Ctrl+C завершает весь процесс. При скрытии главного окна в трей включённый персонаж остаётся. Реплики/состояния/анимации/fullscreen относятся к T29, пункт отключения реплик пока сохраняет настройку для него.

Companion.json рядом с tasks.sqlite3 хранит enabled/pet/size/x/y/muted, не входит в копии задач. Изменения и чтение выполняются в фоне, запись после переноса отложена на 200 мс и сбрасывается при выходе. При изменившемся экране координаты ограничиваются доступной областью. Повреждённые настройки не применяются/не затираются автоматически, новая явная настройка позволяет сохранить корректный файл. Ошибка картинки скрывает окно и отражается в настройках.

Проверки: `uv run --locked pytest tests/test_companion.py -q`, для настоящего X11 — та же команда с `RITM_UI_PLATFORM=xcb`. Native-сценарий использует XTest через имеющиеся libX11/libXtst и восстанавливает курсор. Весь запуск/фокус/настройки тестируются на временном профиле, включая новый процесс и один SIGINT. Wheel собирается `uv build --wheel`; проверено включение трёх оригиналов и QML, новая standalone-поставка ожидает T30. Windows/Wayland и физическая смена нескольких мониторов не проверены.


## T29 — состояния, реплики и полноэкранная работа

«Компаньон» → настройте частоту, предложение перерыва (5–240 минут), отключение реплик, уменьшение анимаций и скрытие при полноэкранной работе → «Применить». Всё работает без ИИ и сети. Статичные JPG не меняются: под картинкой видны «Ожидание», «Работаем», «Пауза» или «Задача выполнена!», короткая реплика исчезает через 8 секунд. Завершение последнего потомка также отмечает завершённую главную задачу. При запуске/обновлении старые завершения не празднуются.

Частота — ограничение, а не периодическое напоминание без причины: редко не чаще 5 минут, обычно 2 минут, чаще 30 секунд между любыми репликами. Сообщения внутри ограничения не копятся в очередь. Предложение перерыва считает активное время после начала/продолжения фокуса; пауза, системный сон и блокировка начинают отсчёт заново после возобновления. Повторный интервал возможен, если работа продолжается. Ничего не останавливается автоматически. Mute выключает только текст реплик, состояние остаётся.

На X11 нужен имеющийся xprop: локальный асинхронный процесс проверяет активное fullscreen-окно примерно раз в секунду. Это не сеть. После выхода из fullscreen включённый персонаж возвращается, ручное скрытие и выключение сохраняют приоритет. Отказ/таймаут xprop показывают статическое пояснение, последнее известное состояние сохраняется до успешной проверки; можно отключить автоскрытие вручную. Без адаптера Windows/Wayland или без xprop используйте временное скрытие. Закрытие приложения останавливает также этот процесс.

Старые companion.json T28 читаются без изменения файла; новые defaults: frequency=normal, break_minutes=60, reduce_motion=false, hide_fullscreen=true. Явное применение сохраняет расширенный набор. Новых зависимостей и схем SQLite нет. Настоящие анимации и финальный дизайн ожидают материалов; настройка уменьшения анимаций уже сохраняется для будущего отображения.

Проверки: `uv run --locked pytest tests/test_companion_reactions.py -q`; native X11 — та же команда с `RITM_UI_PLATFORM=xcb`. Чистые часы и снимки фокуса позволяют проверить длительности без ожидания минут. Native-сценарий создаёт своё временное fullscreen-окно; отдельная подмена xprop проверяет отказ и 700-мс таймаут без блокировки событий. Данные/окна тестовые. Windows/Wayland/новая standalone-поставка не проверены.


## T33 — текущие исправления I34/I35

T30–T32 отложены пользователем до готовности приложения; запуск из исходников остаётся прежним, выпуск/упаковка/Windows сейчас не выполняются. По отдельному указанию начат T33 из актуального ISSUES.md.

В новом блоке календаря выбираются только активные задачи. Уже сохранённые блоки выполненных задач остаются, их можно переносить и менять время с прежним владельцем. Если задача завершается во время заполнения формы, её нужно заменить явным выбором активной; случайной подстановки другой задачи нет. При пустом списке создавайте независимое событие. Кнопка «+ Блок» у выполненной задачи отключена.

Справа в поле даты/времени нажмите ▦ (для рабочих часов — ◷). Выберите день/месяц/год, часы и минуты измените стрелками, колесом или вводом. «Выбрать» переносит значение в исходную форму; само событие/задача сохраняется её обычной кнопкой. «Отмена» сохраняет прежний ввод, «Очистить» у необязательного дедлайна означает отсутствие срока. «Сегодня» переносит календарь на текущую дату. При узком окне/масштабе 150% содержимое календарика прокручивается, кнопки подтверждения остаются внизу.

Календарик есть у дедлайна задачи и ИИ-черновика, начала/окончания блока/события, ручных моментов фокуса, периода и черновых блоков планирования. Рабочие часы открывают только часы/минуты; окончание допускает 24:00. Поля, уже поддерживающие часовой пояс, показывают необязательное смещение (+03:00); оно сохраняется при выборе. Повторяющийся/несуществующий час по-прежнему проверяет Python. Длительности фокуса/ожидаемое время остаются длительностями, отдельный календарик для них не нужен.

Проверки: `uv run --locked pytest tests/test_ui_fixes.py -q`; реальный X11 — та же команда с `RITM_UI_PLATFORM=xcb`. Сценарии проверяют завершённые задачи/редактирование прежних блоков, 29 февраля/переход года, колесо часов/стрелку минут, отмену/очистку, сохранённый UTC-момент с явным смещением, ISO-период и 24:00/dirty рабочих часов. Новых зависимостей и форматов хранения нет; Windows/Wayland и новая самостоятельная поставка не проверялись.

## T34 — Pomodoro

На узком окне кнопка «Pomodoro» показывает остаток и открывает управление; на широком основные действия видны рядом с таймером. Кнопка над рабочей областью открывает выбор незавершённой задачи и длительностей (по умолчанию 25/5/15, допустимо 1–240 минут). «Начать работу» подтверждает замену текущей фокус-сессии, если она есть. Во время цикла настройки длительности доступны только для просмотра; смена задачи сохраняет общий интервал. Управление рабочей паузой — прежними кнопками фокуса.

После окончания работы счётчик показывает переработку до «Начать перерыв». После четвёртого интервала предлагается длинный перерыв. Время перерыва отдельно от истории работы; после его окончания «Начать работу» требует ручного нажатия. «Завершить цикл» с подтверждением сохраняет фактическую работу и сбрасывает цикл; длительности сохраняются. Перерыв/этап живут в tasks.sqlite3 (схема v11), отдельного файла вне профиля нет. Состояние попадает в резервную копию базы.

С T34a при сне/блокировке перерыв сохраняется на паузе только при включённой автопаузе; обычный выход сохраняет паузу независимо от настройки. После аварии восстанавливается последняя успешная отметка перерыва (обычно каждые 5 секунд, при занятом/недоступном хранилище реже); время выключенного приложения не добавляется. Для рабочей сессии применяется существующая проверка времени окончания. После восстановления начало/продолжение ручное. Уведомления только в приложении и репликой включённого компаньона, без звука/системного уведомления.

Проверки на временных профилях:

```sh
uv run --locked pytest tests/test_pomodoro.py tests/test_focus.py tests/test_backup.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_pomodoro.py::test_pomodoro_gui_and_restart -q
uv run --locked pyside6-qmllint src/ritm/qml/*.qml
```

Новая standalone-сборка здесь не создаётся: T30–T32 отложены пользователем.

## T34a — работа вне компьютера

«Приложение» → «Приостанавливать таймер при сне и блокировке» → «Применить настройку таймера». По умолчанию выключено, также для прежнего профиля: фокусировка и Pomodoro учитывают время сна/блокировки. По пробуждении виден обновлённый таймер/переработка, переход этапа ручной. Включение возвращает прежнюю автопаузу. Ручная пауза сохраняется при любом выборе; приложение не работает во время полного выключения или после завершения своего процесса.

Настройка — focus-settings.json в той же папке профиля, что tasks.sqlite3, вне основной директории исходников. В резервные копии задач не входит. Неверный файл не сбрасывается автоматически; предупреждение предлагает явно выбрать настройку заново. Личные профили проверками не затрагиваются.

```sh
uv run --locked pytest tests/test_focus_settings.py tests/test_focus.py tests/test_pomodoro.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_focus_settings.py::test_sleep_policy_gui_and_restart -q
```

Физическое усыпление/блокировка в автотестах не запускаются: вызываются обработчики и управляемые часы; прежний сценарий D-Bus проверяет включённую автопаузу на изолированной шине.

## T35 — файлы и изображения

В помощнике «Добавить файл…» сохраняет локальную копию в «Материалы». Отметьте нужные файлы; несовместимый формат/модель отключает отметку, оригинал остаётся в библиотеке. Для GPT-6.1 Sol/GPT-6 Astra поддерживаются изображения и документы, точные пределы/форматы — MEDIA_INPUTS.md. Неизвестной модели бинарный ввод не приписывается; можно вручную сменить модель. Подменный помощник по умолчанию остаётся в текстовом режиме T26.

«Посмотреть / обрезать» открывает изображение; поворот на 90° и область в процентах нужно проверить кнопкой предпросмотра, затем «Сохранить копию». Это новый PNG-материал, исходник не меняется. Добавление/сохранение файла не отправляет его модели. В продолжении разговора выбранные файлы передаются только после отдельного согласия; закрытие окна сбрасывает выбор, но не удаляет материалы. Подтверждение предложения одновременно прикрепляет выбранные материалы к задаче.

Новых файлов настроек вне профиля нет: оригиналы и копии в прежней attachments/, данные/ссылки в tasks.sqlite3. Изображения предпросмотра — в памяти; промежуточная копия редактирования временная. В чате не сохраняются бинарные данные/data URL. Новых зависимостей и миграций SQLite нет.

```sh
uv run --locked pytest tests/test_media.py tests/test_file_context.py tests/test_assistant_drafts.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_media.py::test_image_import_preview_resend_and_apply_gui -q
uv run --locked pyside6-qmllint src/ritm/qml/*.qml
```

Проверки реального аккаунта/отправки файла не заменены автотестами; тесты используют подмены и синтетические данные. T30–T32 остаются отложенными.

## T36 — поиск и правка существующих задач

В окне помощника третий режим — «Найти и изменить задачу». Он показывает пояснение о передаче активного списка; выбранная в основном окне задача не ограничивает поиск. Спросите о наличии задачи либо предложите правку. Если нужен только ответ, данные не записываются. Если получен черновик, проверьте «было → станет», при желании исправьте обычные поля/пункты через «Изменить черновик» → «Проверить изменения», затем подтвердите.

При конфликте с параллельной правкой нажмите «Уточнить предложение» и сформируйте заново; старый снимок не перезапишет новые данные. Отмена и история работают как прежде, после перезапуска продолжение только явное. Файлы остаются по T35; доступ к списку не читает файлы автоматически. Демонстрационный помощник ищет точное название и не изображает реальное понимание правок.

Примеры/лимиты и контракт — TASK_UPDATES.md. Новых файлов вне профиля, зависимостей и миграций нет.

```sh
uv run --locked pytest tests/test_task_updates.py tests/test_assistant_drafts.py tests/test_chat_history.py -q
RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_task_updates.py::test_find_edit_and_stale_update_gui -q
```

Настоящие ИИ-запросы и личный профиль в этих проверках не используются. T37 и отложенные T30–T32 не выполняются этим этапом.


## T37c1 — проверка ядра предложений из писем

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_mail_proposals.py -q
```

Не требует аккаунта, модели, сети или UI. Проверяет разбор/preview/применение одной задачи или события, связи/повторы/устаревание/удаление/миграцию и backup. Сам пользовательский поток проверяется tests/test_mail_assistant.py; его GUI-сценарий использует подмены Google/модели и отдельный процесс, допускает RITM_UI_PLATFORM=xcb. Настоящая почта для этих проверок не нужна. Порядок использования — MAIL_PROPOSALS.md.

## T39b — модель сада

Контракт — GARDEN_CORE.md. Новых зависимостей нет. GardenStore пока открывается только явно; запуск ritm не создаёт garden.sqlite3 и не меняет кошелёк/задачи пользователя. Проверки используют временную базу, подставные начисления и отдельный процесс; настоящие задачи/фокус подключаются в T39c.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden.py -q
```

Вкладка сада, архив и включение второй базы в backup ещё не реализованы. Не создавать тестовые начисления в рабочем профиле.


## T39c1 — журнал оплаты времени

Новых зависимостей/настроек запуска нет. Отдельная база GardenStore теперь v2; при явном открытии мигрирует v1. Обычный запуск по-прежнему не открывает её. Не вызывать внутренний reconcile_focus с неполной историей или на пользовательском профиле до подключения согласованного источника T39c2 и backup/restore T39c3.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden_rewards.py tests/test_garden.py -q
```

Проверки используют временные базы, управляемое время и отдельный Python-процесс. Графика/пользовательский интерфейс/основная tasks.sqlite3 этим шагом не меняются.


## T39c2a — журнал задач и доставка времени

TaskStore теперь v13, GardenStore v3. Миграции не включают подписку/сад; обычный запуск не создаёт garden.sqlite3. Контракт и ограничения перед worker — GARDEN_EVENTS.md. Новых зависимостей нет.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden_events.py tests/test_garden.py tests/test_garden_rewards.py -q
```

Ручной вызов GardenEventService.begin допустим пока только на временном профиле. Живой checkpoint нельзя делать до аварийного восстановления сессии. Основной backup понимает v9–v13, но согласованная копия обеих БД ещё ожидает T39c3.


## T39c2b — распределение времени и надбавки

Отдельная GardenStore теперь v4, основная TaskStore остаётся v13. Контракт payments/claims и проверяемая миграция ранее обработанного v3 — GARDEN_CORE.md. Обычный запуск не включает сад. Новых зависимостей нет.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden_payments.py tests/test_garden_events.py tests/test_garden_rewards.py tests/test_garden.py -q
```

При обновлении старого прототипа v3 используйте исходный часовой пояс сервиса: все квитанции проверяются, другой пояс не угадывается. Исходная история до курсора должна сохраняться. При отказе проверки не очищать зеркало/кошелёк/квитанции и не менять версию вручную. Все проверки выполняются на временном профиле.


## T39c3a — ядро достижений

GardenStore v5, TaskStore v13. Миграция не включает сад и не пересчитывает старую историю. Контракт — GARDEN_ACHIEVEMENTS.md. Внутренний сервис явно принимает award_achievements=True; это не настройка пользовательского выключения и пока не используется обычным приложением. После первого начисления нельзя обрабатывать новые события старым режимом без достижений.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden*.py -q
```

Проверки — временные базы и подменные часы. До обычного профиля остаются согласованный backup обеих БД и worker/настройка T39c3b–T39c3c. Обычный интерфейс/выбор тем пока не изменены, новых зависимостей нет.


## T39c3b — парные копии и восстановление

Контракт — PAIRED_BACKUP.md. Основная база v13, сад v6; миграция не включает сад. Формат 1 без сада читается, формат 2 содержит обе базы и проверки пары. Служебные файлы в профиле: .ritm-restore-lock.sqlite3, при незавершённой операции .ritm-restore.json и .ritm-restore-<UUID>/. Они не включаются в архив. Фоновый startup-worker выполняет recover_profile до открытия базы; прямые вызовы хранилищ при pending отклоняются.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_profile_backup.py tests/test_backup.py -q
RITM_UI_PLATFORM=xcb UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_profile_backup.py::test_paired_backup_confirmation_and_narrow_gui -q
```

Прерывание тестируется отдельным процессом с os._exit на временном профиле. Нельзя удалять страховочные файлы при ошибке recovery: сначала устранить причину записи/проверки, затем повторить recover_profile. При успешном restore обычный worker T39c3c должен перечитать всё состояние сада по новому поколению. Никакой обычный профиль в этих проверках не используется.

## Подключение сада — T39c3c

«Сад» → «Учитывать работу для сада» включает доставку наград и создаёт garden.sqlite3 при первом явном выборе. По умолчанию выключено. Прогресс виден в этом же окне; поле/магазин появятся в T39d. Условия открытия космоса/джунглей отображаются в «Вид» и проверяются в worker. Ранее выбранная тема сохраняется, но после смены повторный выбор закрытой темы требует достижения. Контракт и ошибки/повтор/restore — GARDEN_RUNTIME.md; новых файлов настройки/зависимостей/версий схем нет.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden_runtime.py tests/test_appearance.py -q
RITM_UI_PLATFORM=xcb UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked pytest tests/test_garden_runtime.py::test_garden_worker_gui tests/test_appearance.py::test_theme_scale_shortcuts_and_restart -q
```

Обе команды используют временные профили и управляемые часы, без личного сада/Google/ИИ/платных запросов. Native-сценарий проверяет включение, 2 часа перед завершением/надбавку, выключенный промежуток, остановку таймера, ошибку доставки/повтор, аварийный startup без оплаты отсутствия, restore с меньшим revision и прежнюю тему. Скриншоты сохраняются в временной папке pytest.

## Графика и декор сада — T39d1

Подготовлены допустимое размещение декора, проверяемый каталог 98 PNG и чистая проекция сцены/выбора клеток. Окно приложения пока без поля; T39d2 подключит QML/команды. Контракт/ресурсные пути/оси скамейки/переходы — GARDEN_SCENE.md. Пакет включает только игровые папки/манифесты (99 PNG с общей вспомогательной травой), без исходников генерации/макетов.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_garden_scene.py tests/test_garden.py tests/test_garden_runtime.py tests/test_profile_backup.py -q
UV_OFFLINE=true UV_CACHE_DIR=/tmp/ritm-uv-cache uv build --wheel --out-dir /tmp/ritm-t39d1-final-wheel
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync python scripts/check_garden_wheel.py /tmp/ritm-t39d1-final-wheel/project_ritm-0.1.0-py3-none-any.whl
```

--no-sync использует уже установленное окружение с uv.lock, без повторной пересборки editable при правке упаковки. Для нового окружения сначала uv sync --locked. Первая сборка требует доступных зависимостей hatchling; после получения сборочных зависимостей проверена офлайн-сборка из кеша. Версия имени wheel берётся из ritm.__version__; при изменении версии подставить фактически созданный файл. Скрипт ставит локальный wheel во временную папку без зависимостей/сети и проверяет импорт/Qt PNG/проекцию из другого каталога, не меняя .venv и личный профиль. Standalone/Nuitka не пересобраны, T30–T32 не запускаются этим шагом.

## Редактор сада — T39d2

«Сад» открывает отдельную страницу. Включите учёт, купите побег, выберите его в инвентаре и нажмите «Разместить», затем свободное основание. Escape/правая кнопка отменяют размещение. Грунт меняется отдельным режимом, рост требует полной дозы удобрения, продажа растения подтверждается. Кнопка «Прогресс» сохраняет прежние сведения; полные месячные достижения — T39d3. На узком экране «Предметы» открывает панель поверх поля, 1×/2× не изменяет масштаб текста. Контракт — GARDEN_EDITOR.md.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_garden_editor.py tests/test_garden_runtime.py tests/test_garden_scene.py tests/test_profile_backup.py tests/test_appearance.py tests/test_focus_settings.py -q
RITM_UI_PLATFORM=xcb UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_garden_editor.py::test_garden_editor_gui tests/test_garden_runtime.py::test_garden_worker_gui tests/test_appearance.py::test_theme_scale_shortcuts_and_restart -q
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pyside6-qmllint src/ritm/qml/*.qml
```

Сценарии используют временные профили и управляемые часы. «Не удалось подтвердить действие» означает, что конверт сохранён в текущем процессе: «Проверить действие» повторяет тот же UUID, не новую покупку. Конфликт после restore/другого изменения обновляет снимок и не применяет старую команду. Ошибка графики не сбрасывает кошелёк; исправить установку и нажать «Обновить сад». Скрытие страницы/выключение снимают графический Loader, финансовый учёт следует своему переключателю. Все операции/ресурсные проверки выполняются в storage-worker. Windows/Wayland/самостоятельная поставка по-прежнему требуют отдельной проверки.

## Достижения сада — T39d3

В «Сад → Прогресс» доступны месячные цели, выбор сохранённого месяца и постоянные
открытия. Это просмотр, а не отдельная команда начисления. Текущий месяц без
событий показывается пустым; архив имущества/избранное остаются T39e.
При фокусе поля Shift + стрелки выбирают клетку, Enter выполняет действие,
Escape отменяет размещение, обычные стрелки прокручивают вид.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_garden_progress.py tests/test_garden_editor.py tests/test_garden_runtime.py tests/test_garden_achievements.py tests/test_garden_scene.py tests/test_profile_backup.py tests/test_appearance.py -q
```

Новых зависимостей нет; ранее добавленный tzdata остаётся в lock. Проверки
используют временные профили. Windows/Wayland и самостоятельная поставка
требуют отдельных проверок.

## Стабильность при фокусировке — D05

Периодическое сохранение сада/Pomodoro не должно делать кнопки неактивными,
показывать общую загрузку или возвращать прокрутку карточки назад. Принятое во
время фоновой записи действие выполняется следом в том же worker, включая
выход из приложения. Частота сохранения, учёт времени и правила наград прежние.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_focus_stability.py -q
```

Проверки создают временный профиль и реально работающий таймер. Барьер на
границе checkpoint позволяет проверить состояние окна, прокрутку и сохранность
команды без случайных ожиданий пятисекундного таймера. Нативная проверка Linux
использует `RITM_UI_PLATFORM=xcb` перед той же командой.

## «Сумерки» — D07

Выбрать «Параметры → Вид → Тёмная · Сумерки → Применить». На узком окне доступ через
«Параметры → Вид». «Тёмная · Графит» остаётся прежним вариантом. Сумерки
доступны сразу, включать сад не требуется; выбор сохраняется после перезапуска.
Внесены верхняя навигация, сине-серые поверхности/лавандовый акцент, общие
поля/меню/диалоги, компактная навигация и подсветка ошибки обязательного названия.

```sh
UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_dusk.py tests/test_appearance.py tests/test_focus_stability.py -q
```

Данные/схемы/зависимости прежние. Обычный запуск по-прежнему `uv run --locked ritm`.
Персональный профиль при разработке не переключается. Применённые рекомендации
Taste/Impeccable и границы их проверки — docs/design/dark/DUSK.md.

## Навигация — D08

Во всех темах «Параметры» раскрывает «Копии», «Приложение», «Вид», «Компаньон».
Отдельные кнопки убраны, помощник остаётся доступен в навигации. Настройки
оформления теперь открываются через «Параметры → Вид». Меню работает мышью,
Space, стрелками/Enter; Escape и повторное нажатие закрывают его.

Проверка: `uv run --locked --no-sync pytest tests/test_appearance.py tests/test_dusk.py tests/test_desktop.py tests/test_companion.py tests/test_backup.py tests/test_profile_backup.py tests/test_focus_stability.py -q`.

## PNG-компаньоны (T29a)

Runtime-материалы: assets/ritm-red-dragon, ritm-kitten, ritm-jack-russell (manifest.json + frames). Не редактировать исходные PNG/JPG. Wheel force-include переносит эти файлы в ritm/assets; previews и HTML не нужны. Проверка: `UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_companion_animation.py tests/test_companion.py tests/test_companion_reactions.py tests/test_companion_shutdown.py tests/test_pomodoro.py -q`. Native X11 — отдельно с RITM_UI_PLATFORM=xcb. Standalone/Windows требуют отдельной проверки.

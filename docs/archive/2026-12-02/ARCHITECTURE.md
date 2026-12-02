> Архив на 2 декабря 2026. Историческая запись, не текущая инструкция.
> Актуальная навигация: [документация](../../README.md).

# Архитектурная основа

## Versioned Linux install — T30a2

scripts/install_linux.py — stdlib локальный installer, без download/auto-run.
Версии живут отдельно от профиля; verified staging → durable tree → atomic
current symlink → register menu. Stable shell launcher resolves real directory
before exec. Flock сериализует установки; ошибки активации восстанавливают
прежний current. Старые payload dirs не удаляются. schemas извлекаются AST
из storage/sqlite.py и garden.py, записываются в frozen report. Installer
отказывает при необходимости миграции: backup/health rollback — T30a3.
Профиль читается immutable/read-only без создания SHM, pending restore/WAL/
profile lock блокируют обновление. Custom --profile закрепляется в launcher.
Helper install_launcher.atomic_write поддерживает mode до rename и fsync dir.
В output допускаются ровно install_linux.py/install_launcher.py, не app sources.

## Linux menu launcher

scripts/install_launcher.py — stdlib helper вне runtime package: проверяет
ritm.bin, атомарно записывает управляемые desktop entry/icon в XDG_DATA_HOME,
восстанавливает прежние файлы при ошибке; профиль не открывает. Helper входит
в frozen build-info и копируется в standalone рядом с ritm.bin. Разрешённые .py в output — два stdlib install helpers, не исходники приложения.
app.py задаёт desktop ID org.projectritm.Ritm и иконку из пользовательской темы;
при пустой теме offscreen использует установленный SVG напрямую. Новый helper
и общая точка входа одинаковы в обоих клиентах и корневых исходниках.
Exec escaping проверен по https://specifications.freedesktop.org/desktop-entry/latest/exec-variables.html
и desktop-file-validate; native закрепление на панели ещё не проверено.

## Три комплекта и общие изменения

Актуальное правило — PROJECT_LAYOUT.md: общие правки переносить в оба
клиента и корневые исходники; sync-only — в полную версию; backend — Ritm-server.
Нельзя перезаписывать различающиеся storage adapters целиком. Guard:
scripts/check_desktop_variants.py; каждый build имеет собственный allowlist.
Это заменяет прежнее правило о правках только в автономной папке.

## Автономный источник релиза с 30 ноября

Ritm-Decktop — отдельный основной проект desktop-сборки. Его storage/sqlite.py
содержит только CalendarArchiveMixin, RecurrenceMixin и GardenSourceMixin;
Sync mixins/transport/queue/capture отсутствуют. storage/database_compat.py
содержит исторический DDL для прежних профилей/backup, не сетевую логику.
Общий src/ вне этой папки пока сохраняет разработку полной версии; нельзя
заменять им автономные файлы. Комплектность/проверки: DESKTOP_SOURCE_AUDIT.md.

## T30p — изолированные входные данные компилятора

scripts/release_inputs.py создаёт content-addressed snapshot по
packaging/desktop-inputs.json: точный код/QML, manifest-referenced ресурсы,
зависимости/лицензионные notices и Copilot executable. Личные профили/сервер/тесты
не являются runtime inputs. build_linux.py проверяет целостность и окружение,
компилирует отдельную рабочую копию и проверяет состав output; прежний dist
не заменяется. check_prepared.py проверяет Qt-ресурсы и запуск с временным профилем.
Подробности и границы проверок — packaging/LINUX.md; standalone ещё не собран.

## Desktop release discovery — T30b1

ui/updates.py: isolated async QNetworkAccessManager, fixed public latest endpoint,
bounded reply/timeout, numeric stable comparator, QSettings skip версии. app.py
запускает один check после загрузки окна, закрывает reply при выходе; smoke и
--no-update-check исключают сеть. Main.qml показывает предложение; явное согласие
открывает fixed GitHub release URL через QDesktopServices. Нет установки/выполнения
кода, профиля в запросе, связей с sync server или AI credentials. UPDATES.md.


## Третий блок — atomic inbound lifecycle

Tasks v25: SyncLifecycleMixin (completion/version/capture evidence и orphan captions), SyncMergeMixin (review token/choices), application InitialMergeService (backup/review/apply). Схемы, правила сохранения и границы runtime — SYNC_BLOCK3_ACCEPTANCE.md. Предыдущие записи об unsupported role/completion/calendar gates ниже — история, заменены этим блоком. Garden v7 и зависимости прежние.

## Локальный календарный архив

TaskStore включает CalendarArchiveMixin, tasks schema v24. work_block_archive — пользовательское состояние видимости с причиной root/block; staged backup удаляет только remote stamps. Incoming guarded restore использует физическую строку, избегая duplicate ID. Контракт и граница интеграции: SYNC_CALENDAR_ARCHIVE.md.

## Incoming ordinary trash lifecycle

sqlite._archive_node теперь общий owning path для manual/incoming transactions. Incoming сохраняет topmost pruned branches перед final tree и root deletion в прежней локальной trash, не чистит files/identity/calendar rows. Restore-event intermediate writes не дают garden awards. Delete/restore nodes требуют новый epoch относительно applied+own effects. Linked calendar source gates и оставшиеся role/reward paths — SYNC_INCOMING_TRASH.md. Schema v23/garden v7 прежние.

## Incoming storage / schema v23

SyncInboundMixin хранит отдельный sync_applied_snapshot, читает canonical DTO + pending + reserved local owners в одной transaction и пересчитывает plan под write lock. Verified own receipt/body proof снимает ложный local divergence, не защищённую очередь. Non-destructive ordinary/category/calendar и retention атомарны с source garden mirror без наград; остальные role/archive/completion/orphan paths явно gated. SYNC_INBOUND_STORE.md. Garden v7/deps прежние.

## Inbound preview: начало третьего блока

sync_inbound.plan_inbound — bounded pure three-way decisions, один local record на canonical root-role, protected keys, отдельный последний APPLIED snapshot вместо outgoing cache. Retention/absence не удаляют local history, retire_rule не архивирует tree; dependency/UUID/epoch guards. Никакого SQL apply/rewards/cursor. SYNC_INBOUND_PREVIEW.md; следующий owning adapter и durable applied baseline.

## Второй блок: приёмка

SYNC_BLOCK2_ACCEPTANCE.md фиксирует category/calendar/AI capture. sync_calendar_effects вычисляет только calendar side effects уже проверенного typed source transition. Receipt+snapshot guard сверяет обязательные linked block effects атомарно с ledger/cache. Stable lineage расширяет own cascade proof на regular/history/canonical roots; skipped sources не публикуют blocks. Schema v22/garden v7 прежние. Дальше inbound/merge/rewards.

## Calendar queue preparation

SyncPrepareLoopMixin включает SyncBlockPrepareMixin. Полное regular/history/lineage покрытие предшествует block command. Fact UUID закрепляет frozen request; ack+covering snapshot очищает только его block prefix в общей transaction. Confirmed identities меняют wire link, не local WorkBlock. Ordinary cascade proof связывает block marker с точной revision root-delete receipt. SYNC_BLOCK_PREPARE.md. Schema v22/garden v7 прежние.

## Журнал календаря / второй блок

SyncBlockCaptureMixin и schema v22: atomic calendar before/after + logical root archive/restore, intent/regular anchors. Pending calendar не даёт retire зависимых regular facts. Wire resolver ещё не подключён. SYNC_BLOCK_CAPTURE.md.

## Категории / второй блок

SyncCaptureMixin включает SyncCatalogCaptureMixin: owning _write_category capture
и ensure dependency перед task/regular записью. Task intents идут через global
predecessor. Все календарные insert/update сведены в _write_work_block, включая
AI schedule и mail events; его capture и logical task archive/restore — далее.
Схема не менялась. Контракт/аудит — SYNC_CATEGORY_CAPTURE.md.


## Очередь задач: первый блок завершён

sync_prepare_loop собирает contexts из полного snapshot + receipt ledger и
последовательно готовит regular/history/ordinary lineage. sync_lineage_plan
обрабатывает Task после выхода из повторов, также retained former-history при
explicit restore. Reschedule/promotion offline variants сохраняют фактические
первые экземпляры и промежуточные completion. Source history может сначала
создаваться/восстанавливаться отдельной фазой. Frozen bytes не меняются.

Cross-target generation известна только с explicit cached base и собственной
verified typed-transition ancestry; unrelated foreign epoch сохраняет conflict.
Global UUID owner gate предшествует freeze. Только общий settled с покрытием
каждого fact очищает journal/phases в той же транзакции. Данные пользователя,
lineage, maps и receipts сохраняются. Приёмка/ограничения — SYNC_BLOCK1_ACCEPTANCE.md.


## Сохранённый full snapshot / tasks v21

storage/sync_snapshot.py хранит валидированный bounded full remote snapshot
отдельно от локального дерева и очереди. Verified receipt+phase mappings+snapshot
сохраняются атомарно через внутренний _save_sync_receipt. Источник актуальных
оснований после restart — read_sync_snapshot, а не предсказанные server effects
payload. Старое состояние/конфликтующие entity counters отвергаются. Применение
к локальным задачам и retirement — далее. Контракт SYNC_SNAPSHOT.md.


## Durable regular preparation

storage/sync_prepared.py добавляет SyncPreparedMixin для regular/history: locked recompute→intent+metadata+frozen request, applied receipt→immutable bijective identities/phase ledger в одной SQL транзакции. Tasks schema v20; источник оснований пока explicit context, все facts сохраняются. Контракт и границы — SYNC_PREPARED.md.


## Promotion preparation

sync_promotion_plan расширяет current planner для task/history→regular.
Wire/intent promote_regular и pure plan_promotion_effects сохраняют node UUID
и возвращают type_changed source mark + live regular одной ревизией. Source/
vacant bases и ack provenance обязательны. Схемы v19/v7 неизменны, SQL/сети нет.


## T41c5c2b1 — atomic reschedule

Wire/intent reschedule_regular адресует old rule, payload new rule с тем же
root/структурой UUID; общий payload_matches_target сохраняет прежнюю строгость
остальных действий. Applied epoch+1; pure effects — old regular mark + new
regular одной revision/epoch при явном vacant_rule_id. Current planner сначала
согласует старый current, затем reschedule; подтверждение относится к одному
transition_change, поздние новые правки не поглощаются. Два known bases и
future ledger ack нужны, cross-target base не угадывается. Цепочки/другие
compound cases далее, HTTP/auto enqueue/retire нет. SYNC_RESCHEDULE.md.

## T41c5c2a — current regular next-step proposals

sync_regular_plan.py готовит одно действие на rule с известными counters:
согласовать current body, затем canonical latest rollover, затем stop/delete
точного root. Birth DTO proof даёт local/server UUID pairs; неподтверждённые
барьеры/frozen/current-day/compound/template cases не обходятся. Acked barrier
markers предотвращают вечное повторение prune/restore. Проверка журнала/UUID/
codec/node IDs общая в sync_regular_changes.py. TaskStore.prepare_sync_regular
читает binding/facts одним snapshot и считает после release. Без writes/retire/
сети, schemas v19/v7/deps прежние. Полные границы — SYNC_REGULAR_PLAN.md.

## T41c5c1 — чистая подготовка history proposals

integrations/sync_regular_changes.py владеет DTO/проверкой RegularChange, storage
их импортирует. integrations/sync_history_plan.py не зависит от SQL/Qt: полный
журнал + явные server generation/bases/identity mappings → history proposals/
blocked/unchanged. Все facts остаются remaining; нет enqueue/consumption/freeze.
TaskStore.prepare_sync_history читает binding/facts одним snapshot и считает
после release lock. Retention/delete/node/current/type/frozen guards, без
выдуманного base/UUID/дат. SQL schemas v19/v7/dependencies прежние.
Границы доверия и следующие resolver части — SYNC_HISTORY_PLAN.md.

## T41c5b — history/detach/restore, tasks v19

sync_regular_capture расширяет факты до OccurrenceRecord и day; tiny
sync_regular_roots сохраняет rule/day/root после stop/detach/delete/purge.
History reopen/deadline атомарно удаляет membership, последующее completion
остаётся ordinary. Restore явно отличается от save; delete без тел.
Source читает membership, а не sync metadata. V18 journal пересоздаётся атомарно
с сохранением seq/anchor/JSON и восстановлением доступной lineage; недостающая
не выдумывается. Backup staging чистит roots, pair rollback сохраняет.
Resolver/сетевые барьеры/known base ещё впереди; SYNC_REGULAR_CAPTURE.md.

## T41c5a — durable regular facts, tasks v18

storage/sync_regular_capture.py расширяет capture: неизменяемые before/after
RegularRecord/TaskRecord, порядок regular seq + anchor последнего обычного intent.
Hooks current write/save/schedule/rollover/stop/delete в транзакции дерева/метаданных.
Это локальные факты, не готовый сетевой rollover со случайными desktop UUID.
Пока facts не обработаны, next_sync_sendable возвращает None. History detach/
подготовка команд/зависимости далее. Backup/import чистят staged copy, pair
rollback сохраняет; v17→18 атомарна, flag off по умолчанию. SYNC_REGULAR_CAPTURE.md.

## T41c4 — атомарный opt-in capture, tasks v17

storage/sync_capture.py: флаг/UUID presence, hooks общего _write_task и root archive.
Ordinary create/put/prune/delete/restore вместе с деревом/датами/trash/garden event;
цепочка intentions по цели, frozen bytes прежние. Retained/local history rename
не возвращает старую completion, reopening явный. Connection-local origin guard
не подавляет локальный trash restore. Regular lineage deferred до T41c5.
Backup/import стирают capture/presence только в staging, pair rollback сохраняет.
Миграция v16→17 атомарна, default off; нет HTTP/inbound/UI подключения.
Подробности SYNC_CAPTURE.md; garden v7/dependencies прежние.

## T41c3 — immutable outbox и receipts, tasks v16

storage/sync_outbox.py/mixin TaskStore: SyncBase, FrozenRequest, freeze/get/list,
Receipt save и FIFO candidate. BLOB канонического запроса неизменяем, counter-
основание явное или из applied ancestor той же цели; cross-target receipt не
подменяет основание. Request/receipt соответствуют intent/op/device/server/hash,
rejected/неподготовленная голова не обходится. Нет транспорта/incoming/task apply.

Вынесен общий _read_intent, sanitize backup сначала очищает outbox (только staged
copy); before rollback сохраняет frozen. Schema v15→16 атомарна, старые archive
filters/fixtures обновлены. Подробности SYNC_OUTBOX.md; garden v7/deps прежние.

## T41c2 — согласованный source adapter

storage/sync_source.py добавляет read_sync_source/prepare_sync_preview в TaskStore.
Явный read BEGIN фиксирует все корни/деревья/даты/metadata/категории/календарь;
validation DTO идёт после закрытия транзакции. Source не читает trash/files/
focus/garden/binding/queue и не пишет данные. Waiting templates включены, skipped
тела не запрашиваются. Проекция/выбор дат — прежний sync_projection.

Отключение/архивация current отсоединяет только его occurrence membership,
чтобы completed current после stop/restore оставался ordinary. Старая история
своего rule остаётся. Схемы v15/v7/dependencies прежние. Legacy orphan metadata
не чинится эвристически, предупреждение/границы — SYNC_SOURCE.md. Full capture/
замороженная очередь/transport/inbound ещё впереди.

## T41c1 — durable local intents, tasks schema v15

storage/sync_intents.py — SyncBinding/SyncIntent/QueuedIntent + mixin TaskStore.
Отдельная таблица binding (owner/device/server UUID), immutable desired entity
без секретов, append/idempotent ID/порядок/предшественник. Ограниченный API
ordinary update+intent использует тот же SQLite BEGIN/rollback, что task dates/
garden journal; нет автоматического capture в старых методах/сети/входящих.
Backup очищает только validated staged copy с VACUUM; internal before rollback
не очищается. Прежние v9–14 archives поддержаны, restore требует новой привязки.
Полный контракт/границы — SYNC_STORAGE.md. Garden v7/dependencies прежние.

## T41b3 — чистая проекция и план хранения

sync_projection.py принимает LocalData и неизменяемый Snapshot, без SQL/Qt/сети.
project_local убирает blocked/дубли current/history, предлагает 50 completed и
30 суток календаря; CompletionSelectionRequired блокирует неоднозначный большой
импорт, LocalExclusion не является cloud mark. retain_cloud использует отдельный
серверный completion-order, возвращает эффекты одной revision/marks без текста.
Current templates сохранены вне лимита по решению пользователя. Исходники
профиля/секреты не читаются; подключение source adapter/очереди впереди (T41c).
Правила/границы/лимиты в SYNC_RETENTION.md; схемы/зависимости прежние.

## T41b2b3 — история и согласованные планы регулярности

sync_codec: CalendarRecord и OccurrenceRecord с стабильным id по (rule_id,day),
завершённым прежним TaskRecord, без выдумывания completion date. pages проверяет
один общий пояс для активных правил, даты истории и дубли корней/marks.
sync_transitions.py: calendar_day/history_record/plan_regular_effects; CAS на
известном SnapshotEntry, квитанция и два эффекта одной ревизии. Нет побочных
действий/аутентификации/SQL. Нынешний desktop-генератор не подключён; данные и
schema прежние. Контракт/зависимости offline — SYNC_TRANSITIONS.md.

## T41b2b2 — временная сборка полного снимка

sync_pages.py: строгие SnapshotEntry/Page/Snapshot и SnapshotCollector без Qt/
сети/профиля. Header server/read/set_revision/total, непрерывные offset/курсоры,
проверка графа только перед выдачей результата. Ошибка отбрасывает только staging,
никаких локальных данных/очередей. Лимиты и границы в SYNC_PAGES.md.
Общий внутренний JSON boundary вынесен из sync_operations в _sync_wire.py;
публичные операции/квитанции и их канонические примеры неизменны. Runtime-
применение/защита старых снимков — T41c; история регулярности/общая дата впереди.

## T41b2b1 — чистые операции/квитанции

integrations/sync_operations.py проверяет операции create/put/restore/delete/
prune/stop_regular/rollover и фиксированные квитанции без текста. Canonical hash
связывает квитанцию с op/device/server; verify_receipt проверяет переходы
ревизии/барьера, не заменяет сервер/owner/ledger. rollover_record даёт одинаковые
UUID для rule/day и сбрасывает дерево, но не подключён к desktop. Runtime БД/
зависимости прежние. Поля/границы — SYNC_OPERATIONS.md. Следующий T41b2b2 —
страницы/согласованность, затем серверные переходы/outbox и общая дата.

## T41b2a — запись регулярного расписания в sync

sync_codec.RegularRecord хранит id/first_day/interval_days/current_day/current
(TaskRecord). Явная ветвь kind=regular проверяет календарную последовательность,
отсутствие deadline и отдельный UUID правила; nested task проходит прежний кодек.
Отметка removed/regular не содержит дерева и не допускает retention/root_id.
Это дополнение не опубликованного v1, прежние JSON-векторы неизменны. Сервер/
сеть/Qt/БД не вызываются. Семантика атомарных операций и общий rollover ещё
T41b2b/T41c: codec не выбирает победителя и не предотвращает дубли генерации.

## RPT01 — регулярные задачи

Чистый domain/recurrence.py считает последний наступивший день от якоря и
клонирует дерево с новыми UUID/пустыми отметками. storage/recurrence.py — mixin
TaskStore: recurrence_rules и recurrence_occurrences, схема tasks v14. Миграция
v13 сохраняет garden_source identity; v1–12 создают источник как раньше.
Отбор list_tasks исключает waiting/skipped, get_task сохраняет доступ к старому
экземпляру для локальных связей. История completed не обрезается.

TaskController перед действием вызывает refresh_recurrences с местной датой;
существующий секундный тик инициирует worker refresh на смене дня. Регулярность
в QVariant snapshot, вне Task; изолирована от обычных дедлайнов, есть store-guard
против назначения срока текущему повтору через другой путь. Поля формы и список
расписаний в Main.qml; снятие флажка сохраняет обычную задачу. Сохранение и
замена экземпляра атомарны; пропуск не генерирует выполнение/награду/корзину.
Backup принимает прежнюю v13 и новую v14, проверяет нужный состав таблиц.
Кодек sync v1 пока не знает расписаний: расширение до реальной синхронизации.

## UI01 — тема и навигация независимы

appearance.json содержит theme/scale/panel; panel — left/top. Загрузка старого
файла без panel выводит прежнее расположение из темы лишь один раз; дальнейшая
смена темы/масштаба сохраняет panel. TaskController принимает третий аргумент,
старые двухаргументные вызовы сохраняют раскладку. Main.qml выбирает слот
навигации по panel и размеру окна, без зависимости от палитры. При ширине менее
1040 или высоте менее 510 масштабированных единиц боковая панель временно
становится верхней, настройка не перезаписывается. БД/облачный контракт прежние.


## T41b1 — чистый кодек сущностей

`integrations/sync_codec.py` зависит только от стандартной библиотеки и domain.
Явный список полей, строгие JSON/UUID/даты/числа, отдельная запись удаления
без текста; точный контракт — [SYNC_ENTITIES.md](../../reference/sync/SYNC_ENTITIES.md).
Нет сети/Qt/профиля, модуль пока не используется приложением. Операции/квитанции
и правила отбора истории остаются T41b2/T41b3; миграций и зависимостей нет.

## T41a — согласованные границы синхронизации

SYNC_PROTOCOL.md уточнён по решениям 26 ноября: без E2EE, категории,
первичное объединение с backup/предпросмотром. Уточнение 28 ноября:
собственная регистрация Ритма вместо Telegram-auth, серверный owner UUID,
сгенерированные desktop логин/пароль и recovery secret; Argon2id/проверочные
значения, сессии клиентов/отзыв. AUTH_PLAN.md описывает будущий контракт.
Telegram ID/initData не используются для авторизации или восстановления. 50 завершённых корней,
прошедший календарь 30 суток/будущий, без облачной корзины/серверных копий.
Retention не удаляет локальную историю; user_deleted сохраняет локальную
корзину/вложения. Payload удалённого не попадает в DTO/receipt/change journal.
Служебные отметки без текста остаются для барьера удаления. Календарный блок
старого вытесненного корня может хранить только минимальную подпись/связь.
Словарь — ../GLOSSARY.md. Runtime/миграции/сервер ещё не реализованы.
T41a завершён; следующий T41b — клиентский контракт и синтетические проверки.
До inbound отдельно согласовать награды сада за новые удалённые выполнения.

## T40d2 — панель локальных моделей

`LocalModelPane.qml` подключена в ConnectionPane третьим провайдером.
ConnectionController владеет OllamaTransport/списком/выбором только в памяти;
constructor не обращается к серверу. Список загружается через общий worker,
результат принимается только без отмены. Активация отдельная, смена модели
сбрасывает черновик/контекст; исчезнувшая модель отключается с сообщением.
Нет автоматического выбора другой реальной модели. OllamaAdapter передаётся
обычному AssistantController для всех пяти операций; подпись и история
отличают его от ChatGPT/Copilot/Mock. Safe bindings работают без connection.
Новых файлов/схем/dependencies нет; подробности — OLLAMA.md.

## T40d1 — локальный текстовый адаптер

`integrations/ollama.py` содержит OllamaTransport (только loopback и три API-
операции), список установленных моделей и OllamaAdapter. Перед prepare_text
и /api/chat проверяются метаданные /api/show; remote и не-completion модели
не получают задачи. HTTP чтение в отдельном потоке, shutdown сокета
прерывает ожидание при отмене/deadline, включая HTTP/1.0 тело. Никаких
инструментов/загрузок моделей/ключей. Пять операций, text capabilities,
прежние парсеры/подтверждение. В первоначальном T40d1 UI ещё не подключался; панель — T40d2 выше.
Контракт/лимиты/официальные источники — OLLAMA.md. Зависимости/БД прежние.

## T40b2 — вход и панель Copilot

`integrations/copilot_account.py` владеет isolated COPILOT_HOME/config-dir
в profile/copilot-cli, официальным login subprocess и SDK discovery без
создания сессии/запроса модели. stdout ограничен, в Qt передаётся только
проверенный код входа. Авторизация остаётся в CLI/системном хранилище,
stdin DEVNULL не разрешает plaintext fallback. GH_CONFIG_DIR отдельный;
SDK-клиенты получают disable-builtin-mcps/no-custom-instructions.
`CopilotAccount.adapter()` связывает генерацию с тем же home/config.
Общие _watch/_cleanup вынесены из класса адаптера для discovery.
ConnectionController использует свой последовательный worker/отмену и
сигнал кода. При активации очищает черновик/контекст; неактивный ChatGPT
не сбрасывает Copilot при смене модели/выходе. Локальное отключение не
удаляет глобальный keychain CLI. CopilotPane — отдельная панель в списке
подключений; safe bindings работают и без connection. Схемы/lock прежние.
Ограничения/проверки/путь данных — COPILOT.md.

## T40b1 — адаптер Copilot

`integrations/copilot.py` — синхронный Adapter для worker помощника,
внутри одного запроса отдельный asyncio loop/SDK-клиент/сессия. Общий
prepare_text, только text capabilities, JSON проверяется прежними парсерами.
SDK 0.1.32 — optional extra copilot, импортируется лениво; ошибки — ValueError,
которые уже обрабатывает AssistantController. Отмена/общий timeout охватывают
start/auth/create/send; finally удаляет только свою сессию и останавливает
клиент, при неуспехе stop вызывает force_stop. Временные cwd/config_dir,
пустой available_tools и запрет permission/pre-tool, без BYOK.
Контракт/ограничения/официальные исходники — COPILOT.md. В этом первоначальном шаге UI ещё не подключался; продолжение — T40b2 выше.
Схемы БД прежние.

## T40a — общий контекст помощника

`integrations/assistant_prompt.py` готовит пару JSON-контекст/инструкции
для пяти операций Request независимо от авторизации и транспорта.
`ChatGPTAdapter` использует этот модуль и отдельно преобразует выбранные
бинарные файлы в формат своего API. Ограничения capabilities, разбор ответа
и подтверждение изменений остаются на прежних местах. Новый модуль
не открывает файлы/профиль и не отправляет запросы; Copilot/Claude ещё
не подключены. Схемы БД и зависимости прежние.

## T39e1a/T39e1b — модель и хранение архива сада

`domain/garden_archive.py` хранит текущий GardenState, неизменяемые Garden прошлых
месяцев и ссылки избранного. Ротация сохраняет точный кошелёк, сбрасывает только
имущество нового месяца и увеличивает ревизию. Назад месяц не переводится.
Окно 12 месяцев и максимум 20 избранных ограничивают визуальные снимки;
финансовые журналы, достижения и открытый каталог в этот модуль не входят.
Контракт и план следующего подключения — `GARDEN_ARCHIVE.md`.
GardenStore использует модель: archive_snapshot читает согласованный снимок,
rotate_month и execute/favorite атомарно меняют активный месяц/имущество/отметки
и ревизию. Схема сада v7 добавляет garden_favorites, миграции v1–v6 проходят
в одной транзакции. Очистка не затрагивает финансовые журналы/квитанции.
Парный backup валидирует схемы v1–v7 и содержимое архива; восстановление
сохраняет снимки и отметки, меняя поколение источника по прежнему контракту.
T39e2a подключает ротацию в sync_garden после доставки и допустимого
checkpoint, при включённом учёте. Worker использует тот же фоновой протокол:
пять секунд с работающим фокусом, минута без него; disabled/error/recovery
останавливают таймер. QML сбрасывает выбор/размещение при смене месяца.
T39e2b добавляет ui/garden_archive.py (чистые списки) и выбранный месяц в
worker. Снимки строятся без исторических кошельков; readOnly редактора
скрывает покупки/изменения. GardenPane переиспользует поле для архива,
избранного и текущего участка. Списки имеют отдельный gardenArchiveChanged,
поэтому финансовые checkpoint не переустанавливают меню месяцев.
Конверт команды несёт month; GardenStore.execute проверяет expected_month
после receipt/revision внутри BEGIN IMMEDIATE. Повтор прежней квитанции
допустим, новая запись в архивный месяц запрещена. Favorite изменяет только
отметки через прежнюю сохраняемую команду. Restore сбрасывает выбор по UUID
поколения; отключение по-прежнему выгружает графику. Основная БД v13, сад v7.

T39e3: ui/garden_export.py формирует PNG тем же garden_scene на QImage/
QPainter (без GUI-объектов) и автономный HTML со встроенным PNG/данными.
UI фиксирует immutable Garden и одноразовый токен перед SaveFile; worker
получает этот снимок, не подменяет его актуальным месяцем и не открывает БД.
Проверяются формат/расширение/local URL. Временный файл в целевой папке
fsync/close выполняется до os.replace; ошибка оставляет старый файл целым.
Подробности/версия HTML — GARDEN_EXPORT.md. Схемы и зависимости не менялись.

Стек и пользовательское поведение согласованы в `SPEC.md`. В T01 реализованы точка входа и минимальное QML-окно. Приведённые ниже границы будущих модулей — исходное техническое предложение; модель данных, SQLite-хранилище, основные сценарии задач и их QML-интерфейс реализованы в T04–T09, включая фильтры и базовую корзину.

## Один процесс и локальная база

Первоначально — одно десктопное приложение, без собственного веб-сервера и облачного backend. SQLite хранит структурированные данные. Управляемые вложения лежат в отдельной папке; база хранит относительные идентификаторы и метаданные.

T37a: `integrations/gmail.py` — независимый от Qt/хранилища/LLM read-only адаптер. GmailTransport допускает только GET фиксированных путей Gmail API; GmailReader возвращает ограниченный полный MailBatch либо ошибку. Транспорт подменяемый; токен и Event передаются явно. T37b добавляет integrations/google_auth.py (Desktop PKCE/state/loopback, фиксированный token POST, session/refresh), platform/gmail_credentials.py (отдельный сервис защищённого keyring/память), ui/gmail.py (один worker, Qt-сигналы с ID, подтверждённый запуск браузера, отмена/очистка памяти) и QML GmailPane. AssistantController владеет source/закрывает worker, но не добавляет письма в Request/историю. Восстановление только явное и локальное, refresh — при явном чтении. Запись предложений остаётся T37c. Mail хранит текст только в памяти, ключ аккаунт+message ID и fingerprint содержания подготавливают дальнейшую идемпотентность; сами по себе её не реализуют. Миграции/профиль текущего приложения не меняются. Подробности/официальные источники — GMAIL.md.

Предлагаемая структура после T01:

```text
src/ritm/
  __main__.py       # запуск
  domain/           # дерево задач, веса, прогресс, интервалы
  application/      # сценарии изменения данных, черновики ИИ
  storage/          # SQLite, миграции, файлы, резервные копии
  integrations/     # LLM и разбор выбранных материалов
  platform/         # ключи, трей, сон, автозапуск, окна
  ui/               # QObject-модели и связь с QML
  qml/              # представления и компоненты
  assets/           # изображения и подготовленные реплики
tests/
```

Создавать модули по мере появления поведения; пустые слои и обобщённую систему плагинов заранее не строить.

## Границы ответственности

### Domain и application

Правила дерева, выполнения, весов и недельного прогресса — Python без зависимости от Qt. Сценарий изменения проверяет входные данные и выполняется транзакционно. Завершение ветки, открытие предков и пересчёт прогресса должны представлять одно согласованное изменение.

Application предоставляет одни и те же операции для ручного интерфейса и подтверждённого черновика ИИ. Отдельных привилегированных путей записи для модели нет.

### QML и модели интерфейса

QML описывает отображение, тему, ввод и анимации. Python-модели сообщают об изменениях через механизмы Qt. Недельная полоса и карточки используют результаты одного расчёта; формулы в QML не дублируются.

### Фоновые операции

Сеть, извлечение текста, копирование больших файлов, резервные копии и упаковка не блокируют UI. Конкретный механизм фоновой работы выбрать в T01/T22 с учётом цикла событий Qt. Соединения SQLite использовать в пределах владеющего ими потока; управление транзакциями централизовать.

### Время

Хранить моменты времени с однозначной временной привязкой; отображать в местном часовом поясе. В расчётах сессий отдельно учитывать активные интервалы и паузы. Интервалы, пересекающие полночь/границу недели, распределять по фактическим частям, а не целиком по дню начала.

Текущие часы внедрять как заменяемую зависимость для тестов. Сон, блокировка экрана и восстановление после сбоя обрабатывать разными событиями.

### Хранение и восстановление

Пользовательский профиль определяется средствами Qt, отдельно от исходников и исполняемого файла. Тестовый профиль явно задаётся отдельно. Настройки, база, вложения, история и копии имеют понятные границы; API-ключ в файловый профиль не попадает.

Миграции имеют версии. Копию SQLite получать согласованным способом, учитывая WAL; простого копирования открытого файла недостаточно. База и вложения копируются как единый восстанавливаемый набор. Перед заменой рабочего профиля копия проверяется; неудачное восстановление сохраняет предыдущий рабочий набор. Данные между обновлениями программы сохраняются.

### Адаптер LLM

Первый адаптер — для выбранной модели из SPEC. Перед реализацией проверить актуальные официальные API-документы. Параметры модели настраиваются; секрет передаётся отдельно от сообщений.

Адаптер получает явный контекст и возвращает результат для валидации. Черновик имеет идентификатор; применение идемпотентно. Отмена запроса и поздний ответ не должны приводить к скрытой записи. Изменившаяся задача требует повторной проверки актуальности черновика.

Автотесты используют подменный провайдер: корректный результат, ошибка, задержка, отмена, повреждённый ответ. Реальный платный запрос — отдельная согласованная проверка.

### Платформенные возможности

Отдельные адаптеры: защищённое хранилище, сон/блокировка, автозапуск, трей и особенности окна компаньона. Возможность определяется фактически; неподдерживаемое поведение отражается явно.

Основной текущий стенд: Linux Mint 22.3, x86_64, Cinnamon/X11. Windows и Wayland не считать проверенными по результатам X11.

## Запуск и упаковка

Разработка — CPython в окружении uv. QML и ресурсы включаются в пакет проекта, а путь к ним определяется относительно ресурсов пакета, без зависимости от текущего каталога.

Первый кандидат упаковки — `pyside6-deploy` с Nuitka в явно заданном режиме standalone. Он формирует исполняемый файл и набор необходимых библиотек, включая среду Python. Это отдельный шаг от `uv build`, создающего Python-дистрибутив.

Упаковывать и проверять минимальный интерфейс в начале разработки. Затем повторять упаковку при добавлении влияющих на неё зависимостей и перед выпуском. Подробности — `DEVELOPMENT.md`.

## Журнал технических решений

### T33 — I34/I35: выбор активных задач и единый ввод даты/времени

Пользователь отложил T30–T32 и явно разрешил переход к актуальному ISSUES.md. I34 воспроизводился прямым GUI-утверждением о calendarTasks: источник включал все _rows. Фильтр completed применяется только к списку новых назначений; данные и старые WorkBlock не удаляются. CalendarPane удерживает выбранный UUID, при его исчезновении currentIndex=-1 блокирует создание, вместо подстановки другой задачи. Для редактирования старого блока выполненный владелец добавляется только в локальный список этой формы, переназначение недоступно. Карточка выполненной задачи не предлагает новый task-блок.

DateTimeField.qml — наследник обычного TextField с вложенным modal Dialog. Сохраняет text/objectName и ручной ввод; добавляет календарь понедельник–воскресенье, месяц/год и SpinBox часов/минут с wheelEnabled. Выбранная дата живёт локально до «Выбрать»; текст меняется и textEdited испускается только при принятии/явной очистке. Это сохраняет dirty/проверку черновиков/сохранение часов в существующих формах. «Отмена» не исправляет и не стирает исходный текст, Python остаётся источником проверки интервалов/сроков.

Один компонент поддерживает обычный местный формат, dateOnly/ISO для периода и timeOnly (allow24 для окончания рабочих часов). Явное смещение доступно лишь там, где его уже принимает local_instant. Необязательный deadline очищается отдельным действием. Календарные дни создаются в местный полдень с setFullYear(year, month, day), что правильно обрабатывает годы 1–99, високосность, переполнение месяца и переход года без специального отображения 1900-х; picker не преобразует выбранный момент в UTC самостоятельно. Диапазон лет 1–9999 соответствует Python, дата проходит прежнюю валидацию при сохранении.

Поле встроено в Main/AssistantDialog/CalendarPane/PlanningDialog; прикладные сценарии, SQLite и профильные форматы не менялись. Новых зависимостей/миграций нет. Popup использует тему/масштаб приложения и прокрутку на узком окне. Это функциональная правка ввода, общий будущий дизайн не утверждает.


### T29 — чистые реакции и асинхронное fullscreen-наблюдение

Domain Reactions получает снимок прежней focus-модели, monotonic time, настройки и доступность окна для речи. Возвращает idle/working/paused/happy и одну локальную реплику. Время фокуса не рассчитывается вторично: используются session ID (recoveryId) и elapsed существующего TaskController. Пауза/новая сессия/изменение порога сбрасывают начало непрерывного интервала, обратный сдвиг elapsed не создаёт отрицательного времени. Текст/радость истекают по monotonic через 8 с, общий cooldown 300/120/30 с, очереди нет. Скрытые/выключенные/muted реплики не накапливаются.

TaskController.taskCompleted emits ID только при новом переходе главной задачи в completed после успешной команды complete. Сравнение до/после охватывает каскад нижнего уровня; refresh, backup restore и запуск не создают ложного праздника. CompanionController получает обычный focusChanged и этот сигнал, обновляет реакцию таймером 1 с даже при скрытом основном окне. Бизнес-логика фокуса и запись SQLite не менялись.

CompanionWindow сохраняет отдельный Image и добавляет прямоугольную подпись 88 px под ним, всё без анимации/масштабирования персонажа. Маска и восстановление положения учитывают дополнительные 100 px высоты. Region подписи интерактивен, прозрачный промежуток остаётся сквозным. reduce_motion доступен в state для будущего рендера, текущие изображения всегда статичны.

FullscreenMonitor — отдельный QObject с QProcess: фиксированные вызовы xprop -root _NET_ACTIVE_WINDOW и -id <проверенный hex> _NET_WM_STATE, без shell. Ожидание неблокирующее, таймаут каждого процесса 700 мс, один probe одновременно, период 1 с. Вывод ограничен 8192 байт и не показывается пользователю. Отказ держит последнее известное состояние и выдаёт статическую ошибку; следующий успех её снимает. disable/close останавливают таймеры и процесс. На не-xcb/без xprop автоскрытие явно недоступно.

Fullscreen скрытие отдельно от enabled/ручного hidden; возврат не воскрешает выключенного персонажа. Неизменный результат probe не переставляет окно и не мешает перетаскиванию. Начатый drag при уходе в fullscreen завершается сохранением текущего положения. Новые поля companion.json добавляются только при сохранении, старый набор T28 нормализуется в памяти. Миграций/новых пакетов нет. Настоящие анимации подключатся после готовых материалов, это согласованное отложенное оформление, не подмена статичных JPG.


### T28 — временные статичные персонажи и отдельное окно

Предоставленные пользователем assets/pets/cat.jpg, dog.jpg, dragon.jpg сохранены без изменений. storage/companion.py описывает ограниченный каталог/размеры, атомарные настройки companion.json и поиск ресурса сначала в установленном ritm/assets/pets, затем в исходном assets/pets независимо от cwd. Hatch wheel force-include включает оригинальные картинки без дубликатов в исходниках. Окно CompanionWindow.qml содержит только Image, отделённый от логики положения/команд; будущие анимации заменят этот слой отдельно от задач/SQLite.

CompanionController создаёт Qt Quick Window с Tool/Frameless/WindowStaysOnTop/WindowDoesNotAcceptFocus, прозрачным фоном и маской видимой области. Для JPEG маска — прямоугольник изображения без прозрачных полей; QImage alpha поддерживает статичные прозрачные изображения. Маска и PreserveAspectFit используют одинаковый размер/центрирование. Изображение читается и настройки сохраняются на последовательном worker; QML использует asynchronous image loading. Смена вида/размера сериализована, до готовности картинки окно скрыто. Ошибки изображения и настроек независимы, успешная запись не скрывает отказ картинки.

События мыши обрабатывает eventFilter QQuickWindow; release ограничивает координаты доступным экраном и планирует запись через 200 мс. Подключение/отключение экрана и изменение доступной области также корректируют координаты. При завершении отложенная запись сбрасывается, окно/меню/таймеры/worker закрываются. Close окна перехватывается как выключение персонажа и не завершает приложение; только exit приложения управляет всем процессом. Нет монитора, который мог бы снова показать выключенное окно.

Контекстное QMenu вызывает прежний TaskController.startFocus/changeFocus и открытие главного окна. Нет отдельного расчёта времени или записи focus-таблиц. Временное скрытие — одноразовый таймер 5 минут, enabled сохраняется; выключение отменяет возврат. muted пока только настройка будущих реплик T29. Настройки отдельны от задач/копий/истории, новых миграций или зависимостей нет. Состояния/реплики/animation/fullscreen в T29, здесь лишь статичные картинки и окно.

Проверяемая платформа — Cinnamon/X11; реальный click-through проверяется XTest с учётом DPR. Windows/Wayland и фактическое переподключение нескольких мониторов не считаются проверенными по unit-тесту прямоугольников. Обновлённый wheel не заменяет standalone-проверку T30.


### T27 — текстовые навыки без новых полномочий

Domain Skill — immutable UUID/name/description/instruction с ограничениями, нормализацией и SHA256 отпечатком всего содержимого. storage/skills.py хранит version=1/skills в отдельном skills.json: ограниченное чтение, строгие поля и уникальные ID, до 100 записей/1 МиБ, временный файл 0600 + fsync + replace. Повреждённый файл сохраняется, явное сохранение также не обходит проверку загрузки. Обновление сравнивает прежнюю версию записи, сохраняя прочие навыки. Схема SQLite и архив задач не меняются.

SkillController принадлежит AssistantController, использует отдельный последовательный исполнитель, предоставляет QObject state и selected immutable snapshot. Выбор живёт только в памяти, не включается сохранением записи и не восстанавливается автоматически. SkillPane переиспользуется в чате и планировании; ошибки не сбрасывают текст редактора. Сохранённый ID возвращается редактору, поэтому повтор «Сохранить» обновляет ту же запись. Во время запроса/сохранения панель отключена, изменения библиотеки блокируются также при занятом AssistantController.

Request.skill добавлен в конец контракта. ChatGPTAdapter включает только name/description/instruction выбранного навыка в user input; отдельное постоянное правило приложения ограничивает их роль пожеланиями к содержанию. Инструкция навыка не подставляется в developer instructions. Транспорт, tools и контекст файлов не расширяются. Обычные parse_draft/parse_schedule и транзакционное подтверждение обязательны. MockAdapter остаётся тестовым шаблоном, не исполняет инструкции.

Отпечаток навыка дополняет scope диалога, при отсутствии навыка старый четырёхэлементный scope совместим с T24. Выбор/изменение выбранной версии вызывает отмену и новый диалог, а также отменяет черновик расписания; исторические записи остаются для просмотра. Старый диалог можно явно продолжить только с совпавшей версией. В history label добавлено название; исходная инструкция отдельно не журналируется. Поздние ответы отбрасываются прежними ID/Event, выбор во время запроса блокируется. После перезапуска библиотека загружается без отправки запросов, выбранного навыка нет.

Основание границы user/developer — [Text generation](https://developers.openai.com/api/docs/guides/text), прежнего транспорта — [Models and inference](https://developers.openai.com/siwc/token-sharing-open-source/models-and-inference). Настоящих запросов в T27 не было.


### T25 — рабочие часы и атомарное применение расписания

application/planning.py вычисляет PlanningContext (задача, период, недельные часы, снимок занятости, свободные интервалы и остаток), проверяет строгий JSON blocks/start/end и строит ScheduleDraft. У модели нет права выбирать task ID/ID блоков или менять срок: UUID блоков определяются из request ID. Не более 200 блоков, по 128000 байт для ответа и интервального контекста. Времена нормализуются в UTC, местные рабочие часы вычисляются отдельно для каждого дня; длительность фактическая, разрывы DST не подменяются молча. Текущее время округляется вверх до четверти часа, чтобы предложение на сегодня не устаревало сразу при ответе.

TaskStore.apply_schedule использует существующую applied_proposals в схеме v10: BEGIN IMMEDIATE, проверка квитанции, задачи/занятости/суммы плановых блоков/будущего начала, вставка всего набора и квитанции, единый commit. Ошибка записи откатывает также квитанцию. Application повторно проверяет черновик перед передачей хранилищу. ui/planning.py отдельно сверяет working-hours.json с контекстом; профиль защищён существующим QLockFile, настройки недоступны для изменения во время сохранения. Новых миграций нет.

Working-hours.json атомарно хранит семь интервалов в минутах от полуночи, null означает выходной. Файл не входит в копии задач. Повреждение объясняется, файл не затирается до явного сохранения. PlanningController выполняет загрузку, настройки, сеть и применение в одном фоновом исполнителе; ID/Event отбрасывают отменённый поздний ответ. QML хранит незавершённые правки отдельно; подтверждение доступно после проверки всех правок. Окно модальное, сохранение закрыть нельзя.

Request.operation=schedule и planning дополняют существующий адаптер. ChatGPT использует прежний проверенный транспорт, store=false/stream=true и отдельные инструкции строгого JSON; новых endpoint или учётных данных нет. Контекст содержит только выбранную задачу, пожелания и временные интервалы, без заголовков других задач. MockAdapter заполняет свободные окна последовательно и прямо назван тестовым. При нулевом остатке/пустом free API не вызывается. Это отдельное окно предложений; его черновик и пожелания не записываются в историю чата.

Официальное основание прежнего транспорта: [Models and inference](https://developers.openai.com/siwc/token-sharing-open-source/models-and-inference). Новые реальные запросы не выполнялись.


### T24 — рабочий диалог и локальная история

ChatTurn/Request.history расширяют прежний контракт без новых HTTP-параметров. Проверенные предложения представлены текстом и включаются в user input как данные текущего обсуждения. Рабочий контекст — до четырёх пар/120000 символов; режим, task ID, провайдер и модель образуют границу обсуждения. Явное resumeChat восстанавливает только совпадающую границу из локальной истории. Текущая задача всё равно читается заново перед запросом; сохранённый ответ сам по себе не даёт права записи.

storage/chat_history.py хранит version=1, флаг enabled и записи id/chat/role/text/time/label/необязательная scope. Это отдельный профильный JSON, без изменения SQLite и формата копии. Atomic replace/fsync и временный файл 0600; повреждённая история сохраняется до явного clear. Отключение не сериализует накопленные в памяти сообщения задним числом. При лимите 1 МиБ/1000 записей запись отклоняется, старые данные не ротируются. Байт зарезервирован для отключения сохранения у границы размера.

AssistantController выполняет историю на отдельном последовательном исполнителе; сетевой цикл независим. Эпоха истории не позволяет старым результатам load/append воскресить очищенный UI. Cancel/ID фильтруют прежние ответы. В UI/рабочем наборе до 100 сообщений, диск не очищается этим ограничением. Новый диалог и смена подключения/модели отделяют контекст; после запуска старое обсуждение только просматривается, пока пользователь не выберет продолжение. Файловые тексты не сохраняются отдельно в истории, сообщения могут содержать цитаты; credentials туда не попадают.

AssistantDialog сохраняет состояние подключения и редактор черновика, добавляет журнал, уточнение, явное продолжение и подтверждение очистки. Все сохранённые тексты показываются plain text; длинные сообщения имеют раскрытие. Лимиты/авторизация показываются безопасными сообщениями T23, ввод остаётся для повтора. Полноценный свободный чат вне создания/разбиения задач и менеджер нескольких аккаунтов в этот этап не входят. Реальные запросы не выполнялись.

Основание ручного контекста по подписке: [Preview limitations](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations) — HTTP не использует server-side conversation/previous_response_id, необходимый контекст передаётся в input.


### T26 — явно выбранный файловый контекст

Выполнен раньше T24 по запросу пользователя. Request расширен immutable tuple[SourceText], содержащим только имя и извлечённый текст, без локального пути. application/file_context.py строит каталог живых вложений выбранного дерева и независимых materials. Содержимое не читается при показе списка. На запросе UUID повторно разрешаются из SQLite; чужие прямые вложения недоступны, общая библиотека выбирается явно, дубликаты отклоняются.

integrations/file_text.py запускает ограниченный дочерний процесс для чтения TXT/Markdown/pypdf. Ограничены размер, страницы, текст, память Linux и время; отмена завершает процесс. Читаются только управляемые копии через существующую проверку путей; ошибки не включают системные пути и не вызывают провайдера с частичным набором. Выход парсера не журналируется. Настоящий скан не имеет текста и даёт понятное сообщение. Никаких Files API, hosted File Search или выполнения инструкций из документов нет.

AssistantController асинхронно загружает каталог, фильтрует устаревшие результаты по отдельному ID, затем читает только выбранные файлы в том же фоновом цикле запроса. При отмене поздний текст/ответ игнорируется. AssistantDialog показывает имена и источник, сбрасывает выбор при закрытии/смене задачи. ChatGPTAdapter включает texts как данные в user input, инструкции отдельно запрещают расширять полномочия из файлов. Сохраняется строгая проверка черновика T22 и обычный TaskService. Новых таблиц, текстового кеша и автоматического обхода профиля нет.

Основание выбранного транспорта: [ограничения входа по подписке](https://developers.openai.com/siwc/token-sharing-open-source/preview-limitations), [файлы Responses](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses). В этой версии используется локальное извлечение и существующий текстовый input, что не зависит от отдельной поддержки загрузки файлов моделью.


### T23 — OAuth и запросы по подписке (реализация, реальная проверка ожидается)

integrations/chatgpt.py использует фиксированные HTTPS origin auth.openai.com/api.openai.com и OIDC discovery. Loopback слушает только 127.0.0.1, ограничен ожиданием/таймаутом чтения, не журналирует URL. State, nonce и PKCE создаются заново; повторные параметры и неверный state не принимаются. PyJWT/cryptography проверяют RS256, подпись, issuer, audience, срок и nonce. Выданный client ID сохраняется до обмена code; host ID стабилен. Отдельно проверяется granted scope на использование подписки. При повторном запросе ранее отклонённого разрешения используется prompt=consent.

platform/credentials.py напрямую выбирает Secret Service, обходя конфигурацию сторонних keyring-backend, чтобы исключить plaintext-хранилище. Токены передаются только Python-адаптеру; QML получает состояние аккаунта и каталог моделей. Сбой записи переводит новые credentials в память с предупреждением. Выход удаляет защищённую запись; ошибка удаления показывается. Регистрация сохраняется отдельно без токенов. Заблокированная/отсутствующая коллекция не создаётся и не разблокируется через системный диалог; используется память. Backend подменяется в тестах; настоящий Secret Service с токенами пока не проверен.

ui/connection.py выполняет вход, восстановление, каталог, пробу и выход вне UI-потока. Нет автоматических запросов на старте. Refresh выполняется при необходимости доступа; терминальная ошибка refresh очищает непригодный набор, временная ошибка сохраняет его. ConnectionPane.qml выдаёт отдельное согласие на пробу. ChatGPTAdapter реализует контракт T22: передаётся только запрос и выбранная задача. Смена подключения доступна без активного запроса и сбрасывает черновик. Адаптер захватывается при запуске запроса, отменённые ответы фильтруются ID/Event.

Responses использует store=false, stream=true, инструкции и массив input; без неподдерживаемых полей, tools и платного fallback. HTTP redirect отключён; сетевое чтение ограничено 5 с, общий стрим — 90 с и размером. Результат принимается только с response.completed, ошибки/обрыв/отмена отбрасывают частичный текст. Контрольная проба не содержит задач. Официальные источники и неподтверждённые границы — CHATGPT_CONNECTION.md. T23 остаётся in_progress до настоящего входа и успешной пробы.


### T22 — контракты и подтверждённые черновики

integrations/assistant.py определяет Connection (провайдер, модель, способ авторизации, операции), Request (локальный ID, запрос, операция и только выбранная Task), Adapter.generate(request, cancelled) и MockAdapter. Учётные данные принадлежат будущему адаптеру и не входят в Request. Реальных SDK и сетевых подключений в T22 нет. Следующие адаптеры должны иметь ограниченные сетевые таймауты и учитывать Event отмены.

application/drafts.py разбирает строго ограниченный JSON, отклоняя неизвестные/повторные поля, любые внешние ID, чрезмерную глубину и размер. UUID новых узлов выводятся локально из ID запроса через uuid5. Создание допускает title, description, difficulty, expected_minutes, deadline (ISO с часовым поясом), subtasks и weights. Каждая новая подзадача содержит title и items (строки конечных пунктов). Split принимает только subtasks и weights: новые ветки добавляются к снимку исходной задачи через completion.add_subtask. weights — полный список весов первого уровня, иначе обычное автоматическое распределение. Ограничения ответа: 128 КБ, 100 новых веток, 100 пунктов в ветке, всего до 1000 новых узлов; ожидаемое время до 525600 целых минут. Текст никогда не выполняется как код.

TaskService.apply_proposal повторно проверяет черновик. TaskStore.apply_proposal в BEGIN IMMEDIATE проверяет квитанцию и актуальность снимка, затем использует обычную запись дерева и сохраняет квитанцию. Таблица applied_proposals в схеме v10 не ссылается внешним ключом на задачу: квитанция должна пережить окончательную очистку, чтобы старое подтверждение не создало данные снова. UUID и SHA-256 сохраняются без текста диалога. Копии v9 сначала проходят сравнение со старой схемой, затем обновляются во временной папке, новые копии включают квитанции.

ui/assistant.py отделяет запрос от контроллера списка задач; фоновый исполнитель не блокирует Qt. У каждого запроса свой ID и Event; отменённые и прежние ответы не меняют текущий черновик. Сам запрос не имеет пути записи. Apply работает только для проверенного черновика; после ошибки ввода требуется проверка, после ошибки сохранения возможен повтор. AssistantDialog.qml предоставляет временный немодальный интерфейс просмотра/правок/подтверждения; полноценное окно чата и подключение — T23–T24.


### T21 — интеграция с рабочим столом

platform/desktop.py владеет QSystemTrayIcon, QMenu и отдельным последовательным исполнителем для настройки автозапуска. Основная точка входа использует QApplication для QtWidgets-трея; интерфейс остаётся QML/Qt Quick. Необязательное свойство desktop передаётся отдельно от TaskController, домен и SQLite не зависят от трея. Команда выхода проходит через существующее подтверждение и сохранение фокус-сессии. Крестик с доступным треем скрывает окно без остановки контроллера. Таймер обнаруживает потерю трея и возвращает окно.

platform/autostart.py использует отдельный XDG Desktop Entry на профиль, атомарно заменяет файл и читает сохранённое состояние из него. Нет второго источника настройки в SQLite. Экранирование Exec проверено через desktop-file-validate и реальный GLib gio launch с буквальными специальными символами. Исходники запускаются интерпретатором своего окружения; standalone-ветка команды потребует проверки сборки T30.

Основание: [Qt QSystemTrayIcon](https://doc.qt.io/qtforpython-6/PySide6/QtWidgets/QSystemTrayIcon.html), [XDG Autostart](https://specifications.freedesktop.org/autostart-spec/latest/). Настройки компаньона будут подключены в T28, Windows-адаптер отложен до T32.


### T20 — основа оформления

Appearance.qml содержит семантические цветовые роли и функцию масштабирования размеров. Ключи space/jungle зарезервированы для будущих полноценных тем, пока используют базовые тёмную/светлую палитры. System следует Qt styleHints. Панели получают объект оформления явно, расчёты календарного времени сохраняются в Python.

storage/appearance.py сохраняет тему и масштаб атомарной заменой appearance.json. Настройки отдельны от SQLite и не попадают в архив данных T19. Контроллер загружает и записывает их в потоке хранилища, а QML получает отдельное уведомление.

### T19 — резервные копии

storage/backup.py создаёт архив из SQLite online backup и списка управляемых файлов в снимке. Архив публикуется из временного файла после завершения записи. SHA-256 каждого файла проверяется вместе со схемой, целостностью базы и ссылками. Подтверждение относится к контрольной сумме манифеста. Начиная с T22 новые архивы содержат схему v10; архивы v9 сохраняют поддержку проверки и миграции.

Восстановление готовит новый комплект файлов рядом с рабочим профилем и заменяет внутренние UUID вложений и материалов, сохраняя их связи. Затем SQLite backup переносит проверенную базу в рабочую одной транзакцией. Старые файлы остаются доступными до переключения, после него очистка идёт через очередь T18. При аварии до переключения возможны новые файлы без ссылок. QLockFile удерживается на протяжении работы приложения, чтобы предотвратить конкурирующее изменение одного профиля. Долгие операции идут в существующем потоке хранилища.

### T18 — окончательная очистка корзины

BEGIN IMMEDIATE проверяет, что записи ещё существуют, отсутствуют в активном дереве и не оставляют отдельно архивированных потомков без родителя. Для ветки используются её узлы из снимка до удаления. Для корня очистка распространяется на связанные данные всего владельца. Ссылки на материалы удаляются отдельно от библиотечных файлов. При незавершённой фокус-сессии очистка корня отклоняется.

SQLite v9 фиксирует очередь attachment_cleanup в той же транзакции, что и удаление метаданных. Файлы удаляются после фиксации только по UUID и проверенному расширению. Очередь повторяется при следующем открытии или обновлении профиля. Ссылки и файлы вне подтверждённого списка не обходятся.

### T17a — библиотека материалов

SQLite v8 хранит независимые файлы в materials и связи с владельцами в material_links. Составной ключ не допускает повторную ссылку на тот же материал в одном узле. Проверка живого владельца и запись выполняются в одной транзакции. Ссылки скрываются вместе с узлом и возвращаются при восстановлении. При очистке задачи удаляется связь, общая копия остаётся в библиотеке.

Копирование использует существующий каталог attachments и UUID файла. Библиотека и все ссылки открывают один и тот же сохранённый путь. При резервном копировании T19 обе таблицы и файлы входят в профиль.

### T17 — управляемые вложения

SQLite v7 хранит UUID вложения, владельца, исходное имя, расширение и размер. Корень ссылается на task_identities, а узел проверяется по активному дереву в транзакции. Метаданные переживают пересохранение и восстановление дерева. Список и открытие скрывают записи узлов в корзине.

storage/attachments.py копирует обычный файл блоками в отдельную папку UUID внутри профиля. Скопированный файл записывается до транзакции метаданных. При обработанной ошибке новая копия убирается. Принудительное завершение до транзакции может оставить файл без метаданных. QDesktopServices получает проверенный локальный путь на потоке интерфейса.

### T16 — недельная статистика

domain/statistics.py рассчитывает средний прогресс по локальным датам дедлайнов и обрезает закрытые рабочие интервалы по границам выбранной недели. Разбиение по местным дням использует логику T14. Снимок для StatisticsPane.qml готовится в фоновом потоке. Текущий счётчик просроченных обновляется по часам независимо от выбранной недели.

SQLite v6 связывает дату завершения с постоянным ID задачи. Дата записывается атомарно при завершении, сбрасывается при возвращении в работу и сохраняется при переносе корня в корзину и восстановлении. Миграция оставляет исторические даты неизвестными.

### T15 — сон, блокировка и выход

Адаптер Linux получает PrepareForSleep через системную шину и ActiveChanged Cinnamon через шину сессии. При работающем таймере запрашивается асинхронный delay inhibitor logind. После попытки записи паузы дескриптор освобождается. Очередь контроллера сохраняет время прихода события, включая случай занятой базы. Разблокировка и пробуждение сессию не возобновляют. [Интерфейс logind](https://freedesktop.org/software/systemd/man/latest/org.freedesktop.login1.html).

Окно закрывается после подтверждения и успешной записи завершения. SIGINT/SIGTERM сохраняют возможность остановить процесс из терминала, а незавершённая сессия при следующем старте попадает в сценарий T14.

### T14 — восстановление и правка истории

На первом успешном чтении профиля открытая сессия переходит в режим проверки. Указанное окончание должно быть между последней сохранённой отметкой и текущим временем. Вариант по последней отметке закрывает текущий интервал по его началу или завершает сессию на последней паузе. Команда сверяет ревизию перед изменением.

Ручная запись хранится как закрытая сессия с одним интервалом. При уменьшении длительности обрезается конец рабочих интервалов, при увеличении удлиняется последний. UTC-границы позволяют разбивать интервалы по локальным суткам без начисления пауз. Схема SQLite остаётся v5.

### T13 — фокус-сессии

В схеме v5 focus_sessions ссылается на постоянный реестр task_identities, а focus_intervals хранит упорядоченные интервалы фактической работы в UTC-микросекундах. Пауза закрывает интервал, продолжение открывает следующий. Частичные уникальные индексы разрешают одну незавершённую сессию и один открытый интервал на сессию. Смена сессии одной транзакцией завершает прежнюю и открывает новую. Под блокировкой записи сверяются ID и ревизия активной сессии.

TaskController получает снимок и историю в фоновом потоке. Обновление отсчёта раз в секунду работает с этим снимком без обращений к базе. Проверяемые часы передаются в контроллер. Хранение интервалов позволяет позднее распределить время по местным дням и восстановить незавершённую сессию.

### T12a — события без задач

WorkBlock представляет блок задачи (task_id задан, title пустой) либо самостоятельное событие (task_id=None, непустой title). Доменные и SQL-проверки защищают оба варианта. Событие не создаёт фиктивную задачу. Общие UTC-интервалы, пересечения, перенос и изменение размера применяются к обоим; дедлайн и planned_time относятся только к владельцу-задаче.

Схема v4 добавляет title и разрешает NULL task_id в work_blocks. Миграция v1–v3 создаёт новую таблицу, копирует прежние записи, заменяет таблицу и индексы в одной транзакции. LEFT JOIN при чтении возвращает самостоятельные события всегда, а блоки задач — только для живых корней. Реестр и скрытые архивные блоки сохраняются.

Проекция UI передаёт kind=event, isEvent и eventTitle; события показаны фиолетовым. Форма меняет название и интервал, тип/владелец существующей записи неизменны. Защита expected учитывает также название, в хранилище сравнивается полный исходный объект под блокировкой записи. T25 должен учитывать события как занятые интервалы.

### T12 — жесты и защищённое изменение

DayTimeline.qml отображает часы по прошедшему UTC-времени от локальной полуночи: 23/25 часов в дни DST, отдельные подписи одинаковых часов со смещением. Данные шкалы/полосы пересечений формируются в ui/calendar.py. Минимальная визуальная высота короткого блока учитывается при раскладке полос, не меняя длительность и условия конфликтов. Передняя/конечная части ночного блока получают разные разрешения ручек.

CalendarPane использует Drag/DropArea для переноса между днями; отдельный ghost в Overlay хранит снимок источника. При достижении края viewport включается прокрутка. На шкале MouseArea обрабатывает захват с preventStealing, переводит смещение указателя в кратные 15 минут и показывает локальный предпросмотр. Успешный ответ заменяет снимок; ошибка снимает предпросмотр через stateChanged, Escape не отправляет команду. Форма редактирования использует тот же блок, блокируя смену задачи.

change_block в Python выполняет UTC-сдвиг/изменение конца или перенос по локальным дням с сохранением длительности/точности. При неоднозначном дне предпочтительно исходное смещение, при несуществующем времени — отказ. Параметр sourceDay позволяет корректно переносить продолжение ночного блока. Изменения неизменённых полей формы сохраняют исходные секунды/микросекунды.

TaskController проверяет начало/конец из переданного снимка. CalendarService.update_block передаёт expected в TaskStore, где повторное сравнение делается после BEGIN IMMEDIATE; гонка не перезаписывает новый интервал. ID/владелец неизменны, ошибки откатываются. Предупреждения пересчитываются на подтверждённом снимке и не запрещают запись. Схема v3 не меняется.

### T11 — календарный UI

CalendarPane.qml — отдельный компонент недели/месяца и формы блока, Main.qml переключает вкладки и открывает карточку выбранного события. ui/calendar.py формирует локальные периоды и снимки без Qt/БД: полные недели с понедельника, выбор дня, отдельные отметки сроков, дневные части интервалов и форматирование длительностей. Месяц включает соседние дни; узкий недельный вид использует компактные счётчики и подробную повестку выбранного дня.

TaskController сохраняет календарную конфигурацию (mode/anchor/day), отдельный calendarChanged и сообщение результата команды. Навигация, создание и загрузка снимков идут в существующем executor; SQLite и CalendarService используются в том же рабочем потоке. Суммы планового времени включены в снимки карточек. Таймер обновляет текущую дату после полуночи, не перемещая пользователя в другой период. Форма валидирует локальные моменты и достижимость периода до записи; предупреждения допускают сохранение. Окончательная проекция после успешной команды обновляет оба представления.

Блоки хранятся в UTC, дневные сегменты вычисляются по локальным границам суток. Полночь может иметь другое смещение следующего дня; день DST не предполагается равным 24 часам. Повторяющийся час без явного смещения отвергается, несуществующий местный час тоже. Каждый сегмент ссылается на исходный блок, общий planned_duration не суммирует сегменты повторно. Дедлайн не создаёт WorkBlock.

Новый CalendarPane.qml включён в pysidedeploy.spec и wheel. Запуск извлечённого wheel отдельно от репозитория проверяет относительное разрешение обоих QML-файлов; пересборка standalone относится к проверке выпуска. T12 добавит мышиные операции, не меняя правила расчёта календаря.

### T10 — интервалы календаря и постоянная идентичность главной задачи

`domain/calendar.py` не зависит от Qt: WorkBlock неизменяем и хранит канонические UTC-даты с положительной длительностью. Начальные локальные даты проверяются обратным преобразованием через UTC, чтобы отвергать несуществующий час DST. Повторяющиеся часы задаются однозначным смещением/fold; длительность считается между UTC-моментами. SQLite использует целые микросекунды относительно 1970-01-01, без float timestamp. Полуоткрытые интервалы и политика сумм/предупреждений описаны в S05.

CalendarService использует тот же TaskStore. Создание и изменение блока берут BEGIN IMMEDIATE, проверяют живую главную задачу, записывают интервал и читают согласованный контекст задачи/пересекающихся блоков до commit. Чистый block_warnings оценивает этот снимок; предупреждения не отменяют запись. Повторная оценка существующего блока читает задачу и соседей в одной read-транзакции. Изменение сохраняет ID и task_id. list_work_blocks фильтрует по владельцу и/или пересечению с полуоткрытым диапазоном, упорядочивает по starts_us/id. Пересечения с другими задачами тоже учитываются; суммы берутся только для выбранного владельца.

Схема v3: task_identities(id) — постоянный реестр главных задач, work_blocks(id,task_id,starts_us,ends_us) — календарные интервалы. При миграции v1/v2 реестр получает ID живых корней и владельцев записей корзины. Новые/восстановленные корни регистрируются при _write_task. create_task запрещает повторное использование зарегистрированного ID, включая архивный, чтобы другой задаче не достались чужие блоки. Даты защищены SQL-проверками типа/диапазона и положительной длительности.

FK work_blocks ссылается на task_identities, а не на nodes. Удаление корня в T09 сохраняет реестр/блоки; JOIN к nodes с kind=0 скрывает архивные блоки. Восстановление корня делает прежние блоки видимыми автоматически, без изменения старого JSON-формата корзины. Удаление подзадачи не затрагивает интервалы владельца. Финальная очистка T18 должна сначала удалить управляемые связанные данные, затем освободить идентичность; обычное редактирование/корзина этого не делают.

T11 подключает CalendarService к фоновым командам и создаёт локальное отображение недели/месяца. В UI не дублировать UTC-арифметику, суммы и условия предупреждений. Дедлайн остаётся отдельным полем Task и отдельной календарной отметкой; окончание блока не меняет выполнение.

### T09 — навигация и базовая корзина

`domain/task_list.py` — чистая проекция: фильтры, поиск по текстам дерева, группы и сортировка по UTC-моменту срока. now передаётся явно; равенство срока не является просрочкой. TaskController хранит исходные Task и снимки, фильтрует без БД; QTimer раз в секунду проверяет границы и уведомляет список только при изменении результата. Сигналы списка, выбранной карточки, категорий и состояния разделены, чтобы обновление часов не уничтожало ввод в форме. Фильтры меняют выбор на подходящий; после мутации карточка может остаться вне фильтра с подписью. Узкая компоновка показывает список или карточку.

Категории уже существуют в v1. Новая категория и создание/изменение задачи теперь записываются одним соединением и транзакцией. Фильтр использует ID категории; форма передаёт выбранный ID и текст. При совпадении текста сохраняется выбранный ID (в том числе при одинаковых названиях), иначе ввод повторно использует совпадение без учёта регистра либо создаёт новую категорию. Отдельное переименование/удаление категорий пока не реализовано.

Схема v2 добавляет отдельную trash, не меняя таблицы nodes/categories. v1→v2 выполняется под BEGIN IMMEDIATE; DDL и номер версии откатываются вместе при ошибке. Новая база создаёт обе части сразу. Неизвестная версия/подпись по-прежнему не изменяется.

storage/codec.py кодирует версионированный снимок Task: ID/Decimal/aware datetime — текст, длительность — целые микросекунды. Корзина хранит снимки всего дерева до и после удаления, выбранный node_id, уровень и UTC-время удаления. Активный nodes содержит только живую часть дерева; перенос в корзину, пересчёт выполнения/весов и запись активного дерева атомарны. Это позволяет существующему _write_task заменять активные потомки, не затрагивая отдельно удалённые ветки.

completion.remove_node/restore_node — правила удаления/восстановления. Главная задача восстанавливается целиком, отдельная ветка объединяется с актуальным деревом, сохраняя новые изменения соседей и метаданных. Если оставшиеся ID/веса совпадают со снимком после удаления, возвращаются исходные веса; иначе действует автоматическое добавление по S03. Повторяющиеся ID не допускаются; коллизия откатывает восстановление и сохраняет архив. Отдельно удалённый родитель должен быть восстановлен раньше потомка.

В T09 ID удалённого узла остаётся в JSON, а не в активном nodes. С T10 для главных задач есть постоянный реестр и сохраняющиеся календарные интервалы. С T13/T17 нельзя добавлять FK ON DELETE CASCADE к удаляемым nodes для таймерных/файловых данных без расширения сценариев корзины: связи должны переживать перенос и восстановление. T18 завершает сохранность всего связанного набора и явную очистку; базовая корзина T09 не означает готовность этого этапа.

### T08 — интерфейс и фоновые команды

TaskController (ui/tasks.py) передаёт QML простые снимки QVariantList/QVariantMap и отдельные сигналы изменения данных/состояния. Операции последовательно выполняются в ThreadPoolExecutor с одним потоком: каждый вызов открывает свой TaskStore в этом же потоке. Qt-объекты и представления обновляются только после доставки queued Signal в главный поток. На время команды повторный ввод отключён; подтверждённый снимок меняется после успешной записи. При ошибке форма и введённые данные остаются. Длительные будущие интеграции не должны занимать эту очередь хранения.

QML получает backend через required initial property, формулы не дублируются. Создание, основные поля, переименование, выполнение, веса проходят через TaskService. edit_details меняет только метаданные текущего дерева внутри транзакции; UUID/дети/категория сохраняются. create_task берёт блокировку до проверки ID и не допускает перезапись. Все None-веса при создании инициализируются. Наивный ввод срока интерпретируется в местном поясе; неизменённые отображаемые время/срок сохраняют исходную точность и смещение.

Профиль выбирается после настройки имени Qt-приложения: QStandardPaths.AppDataLocation/tasks.sqlite3. --profile явно отделяет тестовый набор; --smoke-test без этого флага создаёт TemporaryDirectory. На завершении executor закрывается до уничтожения backend, QML-движок освобождается раньше контроллера. SIGINT/SIGTERM доставляют quit через Qt, heartbeat обеспечивает обработку Python-сигналов.

Main.qml использует светлую палитру и явный фон диалогов, чтобы системная тёмная тема не делала подписи нечитаемыми. Текст пользователя отображается без интерпретации HTML. В T09 добавлены узкая компоновка, фильтры, категории и удаление/восстановление дерева; расширение корзины на вложения и связанные данные остаётся T18.

### T07 — веса и прогресс

`domain/weights.py`: equal_weights, set_weights, initialize_weights, progress. Расчёт распределения выполняется через Fraction и целые сотые процента; результат — Decimal. Это исключает зависимость от глобального Decimal context. Метод наибольших остатков сохраняет сумму 100%; равные остатки разрешаются порядком соседей. Ручной набор валидируется целиком по UUID; неверная сумма не нормализуется молча. Политика нулей, добавления и удаления записана в S03.

completion.add_subtask/remove_subtask объединяют структурное изменение, веса и пересчёт выполнения. TaskService сохраняет результат одной транзакцией; операции выполнения и добавления нижнего пункта инициализируют незаданные веса. Схема SQLite v1 не меняется. Исходные модели и низкоуровневый roundtrip допускают None/произвольный Decimal; прикладные операции требуют полного набора с суммой 100% либо всех None. Создание задачи через TaskService инициализирует веса перед сохранением.

Прогресс вычисляется из дерева, отдельное поле в базе не хранится; QML должен использовать один Python-расчёт. Выполнение и прогресс различаются при нулевых весах: завершение определяется всеми ветками. Интерфейс T08 должен показывать статус по completed. Удаление ветки пока доступно только как программный сценарий; будущая корзина T18 должна обеспечить восстановление и связанных данных.

### T06 — сценарии выполнения

`domain/completion.py` возвращает новое дерево: set_completed каскадно меняет выбранную ветку, add_subtask/add_item добавляют потомка, затем выполнение пересчитывается снизу вверх. Для непустой ветки используется all по непосредственным детям; у листьев и пустой главной задачи остаётся ручная отметка. Пустой список не завершает задачу автоматически. Соседние отметки сохраняются. Данные модели сами не запускают сценарии; при изменении из UI/ИИ следует использовать application.TaskService.

TaskService обращается к TaskStore.update_task: BEGIN IMMEDIATE до чтения актуального дерева, чистое преобразование, проверка сохранения ID главной задачи, запись дерева, commit. Исключение откатывает всё. Callback не обращается к соединению; вложенные операции хранилища не допускаются. Низкоуровневый save_task остаётся для первоначального сохранения/восстановления данных; правила выполнения сосредоточены в domain. С T07 добавление/удаление первого уровня также перераспределяет веса.

### T05 — первая схема SQLite

TaskStore принимает явный путь, владеет соединением в одном потоке и не зависит от Qt. Выбор пользовательского профиля будет в T08. Новая пустая база получает application_id RITM и user_version 1 одной транзакцией. Неизвестная схема или чужая непустая база отклоняется; будущие миграции добавляются явно.

Таблица categories хранит категории; nodes хранит три уровня с UUID, parent_id и порядком среди соседей. Внешние ключи включены, ограничения и триггеры защищают уровни. Обновление задачи сохраняет её ID и атомарно заменяет собственных потомков, сохраняя переданные ID. Коллизия с другим деревом откатывает всё изменение. API удаления пока отсутствует; корзина относится к T18.

Decimal хранится текстом без потери точности; положительная timedelta — целым числом микросекунд (ограничена signed 64-bit); aware datetime — ISO 8601 со смещением. Чтение дерева выполняется одним рекурсивным запросом; чтение списка — в одной read-транзакции. При загрузке данные снова проходят валидацию доменной модели.

### T04 — модель данных

Task содержит только Subtask первого уровня, те — только конечные ChecklistItem (проверяется точный тип). Category существует отдельно; Task хранит необязательный category_id. Неизменяемые dataclasses и tuples защищают модель от обхода валидации обычным присваиванием. При редактировании dataclasses.replace сохраняет UUID. SQLite-адаптер в T05 должен восстанавливать эти же ID, datetime с часовым поясом, timedelta и Decimal, а не создавать новые идентификаторы.

Сложность и ожидаемая длительность доступны только Task. Отсутствие длительности — None; указанная длительность положительна. Вес первого уровня в исходных данных может быть None; его инициализация, валидация суммы и прогресс реализованы в T07. Отметки выполнения являются данными; каскадные переходы реализованы сценариями T06. Модели не импортируют Qt и не выполняют ввод-вывод.

### T03 — технический стенд окна компаньона

Qt.Tool + FramelessWindowHint + WindowStaysOnTopHint, прозрачный фон и маска QRegion работают на Cinnamon/X11. Маска исключает прозрачный фон из обработки кликов. Ручное перемещение работает; состояние активного полноэкранного окна доступно через EWMH/xprop, скрытие и возврат проверены на собственном окне.

Отдельный `scripts/companion_probe.py` использует QtWidgets только как минимальный платформенный стенд, без сохранения данных и подключения к реальному приложению. Будущий интерфейс остаётся QML; применение маски к QtQuick-окну нужно проверить в T28. Синхронный опрос xprop в прототипе не переносить в production: потребуется неблокирующий платформенный адаптер. При сборке приложения исключать scripts из анализа модулей, чтобы технический стенд не расширял runtime-зависимости. Временный круглый персонаж не является выбранным дизайном.

После эксперимента записывать здесь: решение, причину, отвергнутый вариант при существенном компромиссе, проверенный стенд и связанные задачи.

### T01 — 8 ноября 2026

- Python 3.12 выбран по уже установленной и проверенной версии. PySide6 6.12.0 и инструменты фиксируются в `uv.lock`. На этом этапе поддерживается Python 3.12; расширение диапазона требует проверки.
- Hatchling собирает Python-пакет из `src/ritm`, включая QML. GUI-точка входа `ritm` и модуль `python -m ritm` используют один `main()`.
- `app.py` загружает Main.qml относительно установленного модуля. Текущий каталог не влияет на поиск ресурса; проверены отдельная папка и wheel с включённым QML.
- Стиль Qt Quick Controls — Basic, чтобы первая проверка не зависела от системного плагина оформления. Цвета стартового окна временные; полноценные темы относятся к T20.
- `--smoke-test` закрывает окно через 800 мс; это диагностика запуска. Тесты идут offscreen, реальный X11 проверен отдельно. Qt-события обслуживаются стандартным циклом QGuiApplication; фоновых операций в T01 ещё нет.
- База, пользовательские файлы, API и системный трей пока не создаются. Окно T01 закрывается полностью; будущее поведение трея относится к T21.

### T02 — самостоятельная упаковка

- `src/main.py` — тонкий вход для deploy; рабочее приложение остаётся в пакете `ritm`. Это сохраняет совпадение путей QML при обычном и скомпилированном запуске.
- Исходная `pysidedeploy.spec` использует относительные пути. `scripts/build_linux.py` передаёт инструменту временную рабочую копию и устанавливает standalone-режим. Пакетами управляет uv через группу packaging, а не автоматическая установка pip из deploy.
- Версия приложения перенесена в `ritm.__version__`; метаданные Hatchling читаются оттуда. Так runtime не требует editable-метаданных, неправильно сопоставлявшихся Nuitka с именем Python-модуля.
- Nuitka 4.1.1: минимальный воспроизводимый дефект — перенести ту же поставку в кириллическую папку и вызвать `--version`; ASCII-путь с пробелами работает, кириллица вызывает SIGABRT до Python-кода. GDB подтвердил ранний abort. Для исправления выбран Nuitka 4.2.2, где Linux-конвертация путей учитывает locale и UTF-8 fallback. Проверка — `check_linux_build.py --relocation-only`, работающая с настоящей поставкой, а не макетом.
- Контейнерная проверка монтирует только поставку, без исходников и `.venv`, и проверяет отсутствие команды Python. Системные runtime-зависимости зафиксированы Dockerfile на Ubuntu 24.04. Реальный оконный backend проверяется на хосте отдельно.
- Standalone поставляется папкой; tar.gz и SHA256 создаются после сборки. Наличие Python wheel не считается выполнением T02.

### T34 — Pomodoro и существующие фокус-сессии

Pomodoro — frozen dataclass без Qt. Содержит этап idle/work/short/long, цикл 0–3, длительности 1–240 минут, накопленный прогресс интервала и базовую отметку текущей сессии. Рабочее время не записывается вторым журналом: к накопленному прогрессу добавляется разность elapsed существующей FocusSession и базы. Смена задачи/пауза/окончание/подтверждённое восстановление фиксируют эту разность; новая сессия продолжает общий интервал.

SQLite v11 добавляет singleton pomodoro с JSON-снимком. get_pomodoro проверяет полный набор полей и типы, повреждённый снимок не сбрасывается. Публичный change_focus оборачивает прежнюю внутреннюю _change_focus и checkpoint цикла одной транзакцией BEGIN IMMEDIATE. change_pomodoro проверяет ожидаемые revision цикла и активной сессии; переход на перерыв закрывает рабочую сессию и меняет этап одной транзакцией. Ошибка записи/устаревший запрос не оставляет частичного перехода. v1–v10 мигрируются транзакционно; backup принимает прежние v9/v10 и v11, валидирует/мигрирует только временную копию.

Перерыв не создаёт FocusSession. Его время ограничено длительностью, состояние фиксируется примерно каждые 5 с без полной перезагрузки списка, при паузе/системном событии и обычном выходе. Момент фонового checkpoint захватывается до постановки в очередь. После аварии берётся последний успешный checkpoint без добавления времени отсутствия приложения; потеря части перерыва возможна с последнего checkpoint, при занятом/недоступном хранилище дольше обычных 5 с. После перезапуска перерыв приостановлен. Рабочая сессия после аварии проходит прежнюю проверку S06, цикл использует только подтверждённое фактическое время.

TaskController публикует pomodoro и однократный в текущем переходе pomodoroEnded. Остаток/переработка обновляются существующим секундным QTimer. С T34a сон/блокировка ставят на паузу работу и отдельный перерыв только при включённой настройке; inhibitor нужен только при включённой автопаузе активной работы. Обычный выход с работой использует существующее подтверждение; незаконченный цикл остаётся для ручного продолжения. «Завершить цикл» отдельно подтверждается, сохраняет работу и сбрасывает этап/счётчик, оставляя длительности.

PomodoroPane — отдельный QML-компонент с выбором активной задачи, параметрами и ручными переходами. На узком окне остаётся одна кнопка с остатком/окончанием, управление открывается в диалоге с прокруткой. Явный Layout.maximumWidth=Infinity предотвращает сжатие панели до естественной ширины кнопки при обратном переключении в полный вид. Во время цикла параметры не меняются, новая фокусировка продолжает его без второго планового таймера. Во время перерыва обычный старт фокуса запрещён; меню компаньона открывает приложение. Реплики окончания проходят только включённому видимому немутированному компаньону; это приоритетное событие без общего cooldown, обычные предложения перерыва подавляются. Невидимые реплики не накапливаются. Сеть и новые зависимости не нужны.

### T34a — управляемая автопауза

storage/focus_settings.py хранит один строгий bool pause_on_system в focus-settings.json внутри профиля; отсутствие файла означает False без записи. Сохранение атомарно через временный файл/fsync/replace, ошибка сохраняет прежний файл. Повреждённые данные не перезаписываются загрузкой: UI показывает предупреждение, автопауза выключена до явного выбора. Настройка отдельно от базы/резервных копий задач; миграции SQLite и новые зависимости не нужны.

TaskController загружает настройку вне UI-потока вместе со стартовым снимком и публикует pauseOnSystem/focusSettingsError/focusSettingsChanged. Успешное сохранение обновляет поведение сразу; неуспешное сохраняет прежнее значение. pauseForSystem и отложенная очередь проверяют настройку. LinuxPowerMonitor учитывает её при запросе/снятии delay-inhibitor, продолжая принимать события для включения обратно. При False рабочее время и перерыв используют существующие часы с фактическим прошедшим временем, включая сон; Qt обновляет UI после пробуждения. Ни смена настройки, ни пробуждение не снимают ручную паузу и не начинают следующий этап Pomodoro. Остановка приложения/восстановление после сбоя по-прежнему обрабатываются отдельно.

Переключатель и кнопка применения доступны в «Приложение» → «Настройки приложения», независимо от автозапуска. Длинная подпись переносится, окно прокручивается на 640×480/150%. Прежние тесты автопаузы явно включают её; новые проверяют False/True, сохранение, отказ записи, повреждение, работу/перерыв и отсутствие автоматических переходов.

### T35 — мультимодальные входы и управляемые копии

Connection.input_kinds по умолчанию содержит только text; новые поля добавлены в конец совместимых dataclass. Request.files — immutable SourceFile с bytes (repr исключает данные), name/mime/kind без пути. ChatGPTAdapter разрешает image/file только проверенным точным slug gpt-6.1-sol/gpt-6-astra и собирает content parts input_text/input_image/input_file с inline data URL, сохраняя OAuth/stream/store и прежний строковый prompt без бинарных файлов. Повторная проверка количества/размера/MIME перед transport; Files API не используется. Контракт/источники — MEDIA_INPUTS.md.

application/media.py повторно разрешает UUID только среди вложений выбранной задачи/потомков и материалов. Чтение O_NOFOLLOW/O_NONBLOCK, обычный файл, лимиты 8/20 МиБ, отмена между чанками и проверка размера/mtime. Бинарные документы не разбираются локально. Изображение проверяется QImageReader по формату, кадрам и размеру до decode (12 млн пикселей), Qt AutoTransform учитывает ориентацию. Текстовый fallback вызывает прежний T26 worker. QImage/QBuffer/поворот/обрезка/PNG/thumbnail выполняются в фоновом потоке, без новой зависимости и местного OCR.

ui/media.py имеет отдельный последовательный worker и ID результата, чтобы поздний предпросмотр не возвращал прежний контекст. Импорт — явное локальное копирование в библиотеку; закрытие разговора не удаляет уже выбранный пользователем материал. Изменённая копия — новый материал, не перезапись. Preview data URL живёт в RAM, не в истории/настройках. QML MediaDialog показывает изображение/процентную обрезку и отдельно сохраняет копию; AssistantDialog имеет обычный FileDialog и явные отметки перед отправкой.

AssistantController получает capabilities подключения при загрузке каталога, хранит только выбранный текущим сообщением список; история не переносит байты файлов. В продолжении диалога Python требует confirm_files, QML открывает отдельное подтверждение. Идентификаторы материалов удерживаются с проверенным draft. TaskService/TaskStore.apply_proposal принимает дополнительный material_ids и связывает их с корнем в той же транзакции, что дерево/квитанция; digest учитывает отсортированный набор UUID. Пустой набор сохраняет прежние квитанции совместимыми. Удаление материала/отказ INSERT откатывает задачу; повторное применение однократно. Схема SQLite остаётся v11. T36 (все задачи в контексте/корректировки) не реализуется этим шагом.

### T36 — публичный активный снимок и правки одной задачи

application/task_updates.py строит ограниченный active_context без файлов/категорий/календаря/фокуса/корзины/завершённых корней. Лимиты применяются ко всему снимку до адаптера, превышение не даёт частичного списка. Request.tasks/current_time добавлены в конец контракта, часы AssistantController внедряемы. Только режим update использует снимок; прежние режимы не расширяют данные. ChatGPTAdapter добавляет active_tasks/current_time в user JSON, выбирает отдельные фиксированные инструкции без текста задач в developer-части.

parse_update проверяет answer без записи (TaskAnswer) либо изменения одного target ID из снимка. Patch допускает только ограниченные метаданные, существующие node ID с title/completed, новые ветки прежнего parse_draft и веса. ID сохраняются; foreign/duplicate/ancestor+descendant completion отклоняются. Переименование вынесено из TaskService в общий чистый completion.rename_node, каскад/веса вызывают прежние domain-функции. Draft.operation=update добавлен совместимо; TaskService перед применением снова разбирает payload по baseline. Схема SQLite v11/транзакция/квитанция и ссылки T35 не меняются.

AssistantController отделяет поиск от создания/разбиения scope-ключом update без выбранного target, получает свежий список на каждый запрос/уточнение. TaskAnswer становится сообщением, не черновиком. Preview показывает только реальные различия до/после, редактор работает с обычными полями/пунктами без JSON от пользователя. target нельзя заменить через редактор; новый поиск/выбор другой задачи — новым запросом. Полный baseline защищает и не затронутые моделью поля от потери параллельных правок. Отмена/поздний ответ используют прежний request ID/Event, история не содержит служебного полного снимка.

Источники/формат/примеры — TASK_UPDATES.md. Новых зависимостей, настроек и платформенных адаптеров нет. Реальные аккаунты/сеть не нужны для проверок.


## T37c1 — проверяемое ядро предложений источника

Domain/sources.py задаёт SourceRef/SourceLink без Qt/почтовых токенов. Application/mail_proposals.py переиспользует parse_draft/parse_update/WorkBlock и возвращает immutable предложение, текстовый preview и сервис состояний/повторного разбора. SourceRef получен от приложения, не из модельного JSON. Параметр parse_update(preserve_completed=True) разрешает обновление завершённой цели с сохранением каскада; обычный T36 не меняется. Детерминированные UUID создания зависят от источника, новые ветки обновления — от ключа+fingerprint, чтобы избежать коллизий с исходными ветками.

TaskStore v12 применяет запись цели/source_links/mail_proposals одной транзакцией и сохраняет квитанцию/связь после удаления цели. Это метка прежней обработки, поэтому FK на цель отсутствует. Snapshot задачи/события и revision связи предотвращают потерю ручной/параллельной правки. Backup сохраняет новые таблицы и допускает старые v9–v11 с миграцией; строки связей валидируются. Автоматическое копирование текста письма/ответа модели не добавлено. UI/LLM-поток ещё не подключён, T37c2. Полный контракт/ограничения — MAIL_PROPOSALS.md.


## T37c2 — выбранное письмо в помощнике

Request.operation=mail/Request.mail и изолированный application/mail_context.py: только одно письмо, публичный активный snapshot/связанная цель/время, без обычной истории/навыка/вложений. ChatGPTAdapter использует фиксированный MAIL_INSTRUCTIONS и прежний infer, Mock — обозначенный шаблон. Чтение источника и согласие на передачу разделены.

UI/mail_assistant.py — отдельный worker, отмена/Event/ID, ключ модели/аккаунта/фазы входа; принадлежит GmailController, закрывается вместе с ним. Parent AssistantController отражает занятость, ConnectionController отмечает фазу подключения; смена подключения отменяет mail-черновик. GmailPane/MailProposalPane дают выбор/согласие/редактор/plaintext preview/подтверждение. Применение через MailProposalService; снимок соседей события проверяется в той же транзакции, без изменения схемы v12. TaskController/Calendar view показывают проверенные source URLs в карточке/редакторе события; в модель эти URL не попадают. Новых зависимостей/файлов профиля нет. Контракт — MAIL_PROPOSALS.md.

## T39b — модель и отдельное хранилище сада

Граница шага: domain/garden.py — immutable каталог/поле/предметы/экономика и чистый reducer команд; storage/garden.py — отдельный явно открываемый garden.sqlite3, собственные application_id/schema, глобальный точный кошелёк/revision, месячный JSON поля и журнал идемпотентных операций. Монеты — Fraction без float; числитель/знаменатель сохраняются текстом, не округлять каждую долю. Покупка/размещение/инвентарь/продажа/удобрение — один BEGIN IMMEDIATE с проверкой revision и квитанцией. Повтор той же команды возвращает текущий снимок и прежний ID, не выполняет действие ещё раз. Не сохранять полный снимок в каждой квитанции.

Каталог растений использует ID/грунты/footprint принятого plants-v1, стадии 1–4. Геометрия без Qt/спрайтов, вынос кроны не увеличивает занимаемые клетки. Цены декора известны, но его footprint пока не утверждён: поддержаны покупка/инвентарь; размещение декора отклоняется до графического задания, не выдумывать размеры. Отдельная проверка сверяет все 32 записи манифеста, не меняя графику.

Новая база создаётся только явным вызовом GardenStore, без подключения к запуску приложения/реальным профилям. Начальный кошелёк нулевой; внутренний идемпотентный credit принимает точную сумму/ключ будущего начисления, не является кнопкой бесплатных монет и не реализует фокус/достижения. Реальные источники/лимит 12 ч/долг/выключение — T39c, UI/упаковка графики — T39d, ротация 12 месяцев/избранное/экспорт/общий backup — T39e. T39b сохраняет month явно, не переводит его автоматически и не удаляет историю; неизвестная/чужая/повреждённая база не сбрасывается. Рабочая tasks.sqlite3 остаётся v12.

Контракт реализованных команд, транзакций и границы интеграции — GARDEN_CORE.md. Проверки — tests/test_garden.py; графические файлы не изменяются.

## T39c1 — журнал оплаты времени (граница перед подключением событий)

domain/garden_rewards.py хранит неизменяемые окна включения, принятые длительности по местным суткам, накопленную оплаченную длительность и монотонную отметку обработки. Сверка полного снимка рабочих интервалов обрезает их окнами включения и временем наблюдения, распределяет по местным дням и ограничивает каждый день 12 часами. Сохранённый оплаченный максимум не уменьшается: удаление/сокращение формирует долг, который перекрывает будущие минуты; остаток до пяти минут не теряется. Само суммирование истории без сохранённого журнала недопустимо. Перерывы/неподтверждённые аварийные интервалы обязан исключить будущий адаптер источника T39c2.

storage/garden.py мигрирует отдельную БД v1→v2: singleton JSON журнала оплаты. Сверка, кошелёк/revision и квитанция UUID записываются одним BEGIN IMMEDIATE. Снимок основного хранилища должен быть получен согласованно в будущем worker; источники/бонусы/достижения/пользовательский переключатель ещё не подключаются в T39c1. Обычный запуск не открывает базу сада, tasks.sqlite3 v12 не меняется. Перед включением интеграции T39c2 требуется журнал событий основной БД/курсор, согласованный backup двух БД и распределение оплаченной базы по корням; не подменять это опросом одних итоговых счётчиков. UI/применение графики остаются T39d.

## T39c2a — согласованный источник событий и доставка оплаты времени

Ограниченный шаг перед распределением по корням/надбавками T39c2b. TaskStore v13 добавляет garden_source (постоянный UUID источника/флаг подписки) и append-only garden_events. По умолчанию подписка выключена: миграция не создаёт историю задач и не включает сад. Явное begin_garden_source записывает согласованный baseline задач/закрытых рабочих интервалов. После подписки изменения дерева/фокуса и событие сохраняются одной транзакцией; восстановление помечается отдельно, удаление времени отражается tombstone. Источник сохраняет root/session ID для следующего распределения оплаты по корням. Перерыв Pomodoro не является рабочим интервалом.

GardenSourceMixin в storage/garden_source.py скрывает формат журнала и читаемый BEGIN-снимок пакетной доставки. Закрытые части активных сессий допустимы; открытые части принимаются только по явному checkpoint из живого процесса, не автоматически после запуска/аварии. Consumer в application/garden_events.py открывается только явно, проверяет UUID источника и идентичность последнего события перед продолжением. TaskStore не открывает вторую БД и не блокируется её доступностью. GardenStore v3 хранит курсор/зеркало источника; применение события, журнал оплаты, кошелёк/revision и квитанция — одна транзакция. Сбой между БД не теряет события и не повторяет оплату. Записи источника пока не очищаются; безопасный backup/restore двух баз и обычный worker остаются T39c3. Зеркало корней/ID интервалов нужно для T39c2b, оно не выдаёт надбавки само по себе.

Application/garden_events.py содержит чистый переход зеркала/времени и сервис доставки; storage/garden_source_state.py валидирует кодек курсора. GardenStore принимает transition callback от application и вызывает его внутри собственной транзакции, не импортируя application. После привязки источника прямой reconcile_focus запрещён. Автономный уже использованный журнал T39c1 не привязывается без явной миграции. Подробный контракт — GARDEN_EVENTS.md.

## T39c2b — распределение оплаты и надбавки завершения

Domain/garden_payments.py задаёт проверяемый JSON-журнал provenance оплаты: принятые длительности по корням, очередь неоплаченных частей, точные базовые монеты корней и необратимые записи надбавок. Дневной предел распределяется по рабочим частям в хронологическом порядке (при совпадении — стабильные root/session UUID). Отрицательная правка сначала убирает неоплаченные части своего корня; будущие части погашают общий долг и лишь затем оплачиваются. Распределённая сумма точно равна T39c1, остаток сохраняет принадлежность корню. Удаление не отнимает базовые монеты/уже выплаченные надбавки.

Переход task False→True награждает корень без веток либо вновь завершённые первые ветки. Восстановление/baseline/выключенный сад не создают надбавок. UUID получателя записывается один раз; сумма оплаченных долей корня не превосходит 100%, новый вес ограничивается ещё не оплаченной долей. Каждая запись фиксирует действовавшие при выплате сложность, фактически оплаченную долю, базу и сумму. Изменение сложности/веса влияет только на новые, ещё не оплаченные завершения, не пересчитывает старые. Нулевой вес также фиксирует завершение без награды. Корень с ветками не дублирует их надбавки.

Зеркало garden_source_state в БД v4 включает журнал payments. Application переход применяет время, распределение и надбавку; storage сохраняет их с курсором/кошельком/квитанцией одной транзакцией. Миграция v3 сохраняет кошелёк/курсор: уже обработанный источник требует проверки всей старой последовательности по квитанциям и replay только распределения времени, без ретроактивных надбавок. Нельзя выдумывать принадлежность старой суммы по текущему снимку; несовпадение источника/истории/часового пояса останавливает восстановление распределения без сброса данных. Обычный UI/достижения/worker/backup двух БД остаются T39c3.

## T39c3a — достижения и постоянные открытия

Ограниченный шаг перед согласованным backup/restore T39c3b и обычным worker/настройкой T39c3c. Domain/garden_achievements.py хранит immutable состояние знакомства/первой новой задачи, уникальные награждённые корни, оплаченное время и месячные пороги. Учитывается только новая основная оплата (не надбавки/не погашение долга), в местном месяце события начисления; старые записи/выключенные промежутки не компенсируются. Один корень учитывается один раз за всё время, включая переход месяца/повтор/восстановление. Месячные достижения обновляются, валюта/постоянные открытия не отнимаются.

GardenStore v5 добавляет garden_achievement_state. Новый EventReward несёт состояние достижений/фиксированную валюту; применение сохраняет его вместе с payments/claims, временем, курсором/кошельком/квитанцией. Миграция создаёт пустое состояние, не пересчитывает старую историю/не выдаёт валюту. Для ранее включённого прототипа знакомство фиксируется только на первом новом допустимом событии с включённым учётом достижений.

GardenEventService явно принимает award_achievements=True; старый внутренний протокол/его тесты по умолчанию остаются без достижений. После первой награды нельзя доставлять новые события режимом без достижений, чтобы не терять прогресс. В обычном приложении сервиса пока нет; worker T39c3c должен включать весь режим целиком после backup обеих БД. Telegram-награда не существует до T41; космос/джунгли доступны в read model, действующий Appearance пока не меняется. Месячные финансовые пороги и уникальные UUID не очищать ротацией декоративных 12 месяцев.

## T39c3b — согласованный backup и аварийное восстановление пары

storage/profile_guard.py задаёт маркер незавершённого восстановления и GuardedConnection для TaskStore/GardenStore: операции проверяют маркер до/после SQL и откатывают транзакцию при появлении маркера. Служебные копирование/восстановление используют отдельные raw SQLite-соединения. Восстановление pending выполняется первым действием фонового startup-worker TaskController до открытия основного хранилища; при ошибке профиль остаётся заблокирован, данные/страховочные копии не сбрасываются.

storage/profile_backup.py дополняет прежний backup.py. Формат 1 без сада остаётся совместимым; формат 2 содержит обе базы и проверяемый UUID источника/курсор. Снимки снимаются под BEGIN IMMEDIATE в порядке tasks→garden через отдельные read connections/SQLite backup API (включая WAL); очередь не обрабатывается ради снимка. Проверяются точные схемы, содержимое обеих БД и причинно согласованная пара (сад может отставать от головы источника). Старый task-only архив может сохранить текущий сад только при совместимом UUID/префиксе; иначе отказ до публикации, без удаления сада.

Парное восстановление сначала проверяет архив/хеши, готовит remap вложений и страховочные снимки текущих БД. Затем fsync плана/снимков и prepared-маркера, публикация новых файлов вложений/SQLite, fsync и committed-маркер, очистка служебного каталога. До committed любое исключение/обрыв приводит к восстановлению страховочных БД и удалению только созданных этой операцией вложений. После committed сохраняется новая пара, завершается только очистка. Каждый шаг восстановления повторяем; повреждённый план/страховка не игнорируется. Новые Source UUID и rekey source-квитанций в подготовленной паре создают отдельное поколение: старый пакет получателя, прочитанный до restore, не может примениться к восстановленному профилю с тем же cursor. Пользовательские UUID задач/предметов/claims и суммы сохраняются.

Сад/воркер/темы автоматически не включаются, обычное подключение остаётся T39c3c. Подтверждение restore показывает, содержит ли архив сад; настройка темы/ключи/история ИИ не добавляются в архив.

## T39c3c — подключение сада (граница реализации)

Application/garden_runtime.py связывает существующий источник/получатель в последовательном storage-worker TaskController. Источник garden_source/garden_events остаётся единственной сохраняемой настройкой включения: отдельного JSON/второго флага нет. По умолчанию нет подписки и garden.sqlite3 не создаётся; первая явная команда создаёт сад и baseline. После подписки выключенные изменения доставляются для согласованного зеркала, без начислений; отдельный периодический checkpoint отключён. Отсутствующий после подписки/повреждённый сад не пересоздаётся автоматически. Ошибка доставки отражается отдельно и не превращает уже сохранённую задачу в ошибку сохранения.

Оба соединения открываются/закрываются в рабочем потоке, award_achievements=True. После startup-recovery/restore read model полностью перечитывается независимо от revision. Live-checkpoint разрешён только после подтверждения аварийной сессии; выполняется перед ручной отметкой выполнения, выключением, обычным выходом и периодически при живом работающем фокусе. Периодический таймер не работает при выключенном саде/ошибке/ожидании восстановления. Worker дополнительно сохраняет флаг доверия живому фокусу и сбрасывает его при startup/restore, чтобы queued close не доверял устаревшему UI-снимку архивной сессии. Read model публикует кошелёк, прогресс/достижения и постоянные темы; отрисовка поля — T39d.

Appearance проверяет открытия в worker, светлая/тёмная/системная доступны сразу. Ранее сохранённая тематическая настройка сохраняется и допускает смену масштаба; после ухода с неё повторный выбор требует достижения. Это совместимость прежних профилей, не новая награда/достижение. Backup настроек оформления не меняется. Новые покупки/архив/регистрация не входят в этот шаг.


## T39d1 — геометрия и подготовка графического слоя

Domain/garden.py получает утверждённые occupied offsets и допустимые грунты декора: bench ((0,0),(0,1)), остальные ((0,0),); grass/tilled_soil. Координаты/JSON/схемы v13/v6, цены/рост/продажа растений не меняются. Изображения не определяют правила при каждом действии: каталог модели проверяется на соответствие манифесту тестами.

Platform/garden_assets.py читает только игровые manifests/PNG plants-v1/environment-v1 из пакета либо исходников и возвращает неизменяемый каталог с точными размерами/привязками. Различие rock/stone разрешается один раз через catalog_kind. Исходники генерации/макеты/личные данные в runtime-пакет не входят. Ui/garden_scene.py — чистая проекция Garden + каталог в данные для будущего QML: база/маски/внутренние углы/объекты, смещения оснований дерева/скамейки, стабильный порядок, границы сцены и клетки выбора. Файловые операции выполняет будущий storage-worker, не QML.

В этом шаге QML и обычный профиль не подключаются к полю; T39d2 использует подготовленные данные и существующий executor. Проверки геометрии/совместимости SQLite/пары, контракта каждого PNG, переходов и установленного wheel вне репозитория обязательны. Самостоятельную Nuitka-поставку не пересобирать и не объявлять проверенной.

## T39d2 — поле и команды интерфейса

Страница GardenPane.qml использует готовую сцену через отдельный Loader только при включённом исправном саде и открытой странице/видимом окне. Участок 1×/2× без сглаживания, перемещение области просмотра, выбор ромба/предмета и режим размещения с Escape. Магазин/инвентарь/инспектор — панели; узкое окно использует модальный drawer, блокирующий поле. Продажа растений подтверждается, декор не продаётся. Архив/полные достижения пока следующие задачи.

Ui/garden_editor.py готовит проверяемые снимки каталога/предметов/доступности действий из GardenState. TaskController загружает ресурсы и строит сцену только в storage-worker при запросе видимой страницы; геометрия и её сигнал отделены от финансового revision, чтобы тик наград не пересоздавал изображения. Закрытие/выключение/ошибка снимает Loader и освобождает рабочий кеш графики. Restore полностью перечитывает редактор; поколение источника сбрасывает выбор/незавершённое размещение.

Команды передаются с UUID операции, ожидаемыми revision и UUID поколения. GardenStore.execute проверяет поколение внутри BEGIN IMMEDIATE (не только в UI), сохраняя старый внутренний интерфейс без этого аргумента. После сомнительной ошибки повтор использует тот же конверт/UUID; новые действия ждут результата, ошибка валидации/конфликта обновляет снимок без записи. Применение и чтение выполняются в существующем последовательном worker, не в UI. Изменения схем/экономики/автоматического включения не требуются.

## T39d3 — read model достижений и клавиатура поля

Application/garden_progress.py преобразует AchievementState в периоды/карточки
без Qt, файлов и начислений. Garden_runtime добавляет progress к прежнему
summary и пустую форму при отсутствии подписки. GardenProgress.qml только
выбирает период и отображает этот снимок; формулы выплат остаются в domain.
Ошибка доставки скрывает показатели, restore обновляет их на восстановленные.
GardenPane использует тот же выбор ромба/команду для Shift + стрелки/Enter,
сохраняя стрелки для прокрутки и Escape для отмены. Схемы v13/v6 не меняются.

## D05 — сохранение таймеров без блокировки интерфейса

TaskController различает внутреннюю занятость последовательного storage-worker
и публичный busy, блокирующий пользовательские команды. Периодические garden_tick
и pomodoro_tick не меняют публичную доступность контролов, не сообщаются как
пользовательское actionSucceeded и не восстанавливают прокрутку карточки.
Финансовый sync/подтверждение времени сохраняют прежнюю частоту и транзакции.

Если во время checkpoint приходит пользовательская команда, сохраняется одна
ожидающая команда: публичный busy становится true, она выполняется за текущей
в том же worker. Промежуточного уведомления idle перед её запуском нет, поэтому
обычный выход ждёт результата. Прямой close также ставит принятую ожидающую
команду в очередь перед финальным checkpoint и shutdown. Выбор задачи разрешён
при одном только фоновом сохранении; запись и редактирование остаются
последовательными. Garden UUID/revision/поколение не обходятся этой очередью.

## D06/D07 — восстановление контролов и «Сумерки»

Appearance.qml добавляет dusk как вариант общего современного оформления:
legacy-флаг graphite остаётся true для обоих, отдельный dusk управляет палитрой,
радиусами 14/24 и верхней навигацией. Main использует общий набор контролов,
компактное меню и доступные имена значков. Дополнительный свободный ключ хранится
в прежнем appearance.json с theme/scale; достижений и миграции SQLite нет.
GardenPane использует принятые Ui*/Ritm* и подробный GardenProgress из T39d3.
RitmTextField имеет визуальный invalid; проверка значений остаётся в Python.
Источник решений/адаптация внешних навыков — design/dark/DUSK.md.

## D08 — единые «Параметры»

Main.qml содержит одно меню Parameters для копий, приложения, оформления и
компаньона во всех темах. Меню использует прежние имена контролов и те же
обработчики инициализации диалогов; помощник остаётся самостоятельным пунктом.
Открытое меню входит в modalOpen, получает клавиатурный фокус/первый пункт и
закрывается Escape, нажатием вне родителя либо повторным нажатием кнопки.
Хранилища, worker и настройки не менялись. GuiHarness открывает меню перед
прежними кликами по этим четырём действиям, не ослабляя проверки диалогов.

## PNG-анимации компаньона (T29a)

domain/companion_animation.py — чистый проигрыватель таймингов/переходов. platform/companion.py загружает манифест и QImage кадров в существующем worker; отдельный 20-мс Qt timer переключает только frameImage и текущую маску без записи настроек/сигнала общего busy. QML отображает кадр без сглаживания. Три runtime-пакета включают только manifest.json и frames, без previews/HTML. БД/зависимости прежние.

T29c: worker рассчитывает вертикальную компенсацию наземных циклов по последней строке alpha > 128 и anchor_px из manifest. Смещения более 1 px передаются через frameOffset вместе с frameImage; QML и QRegion используют одинаковое масштабирование. Переходы/happy не нормализуются, PNG не перезаписываются.

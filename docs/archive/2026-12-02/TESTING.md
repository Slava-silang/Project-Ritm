> Архив на 2 декабря 2026. Историческая запись, не текущая инструкция.
> Актуальная навигация: [документация](../../README.md).

# Проверка «Ритма»

## T32 — Windows x64

Фактически пройденные автоматические и ручные проверки, ограничения стенда
и результаты проверки безопасности записаны в [отчёте](../../reports/WINDOWS_BUILD_REPORT.md).

## T12c — регулярные задачи первыми

Полный source: test_task_navigation + test_recurrence — 28 passed (32,85 с),
/tmp/ritm-regular-top-final.log. Автономный source через PYTHONPATH=Ritm-desktop/src:
27 passed/1 sync capture case deselected (23,32 с), /tmp/ritm-regular-top-offline.log.
Domain проверяет regular перед overdue, стабильность двух repeats, неизменный
ordinary порядок, completed/search filters; прежние category queries проходят.
Настоящий QML recurrence scenario проверяет controller group/id после создания
и rollover; существующий restart проверен. Future/stop/restore сценарии прежние.
Ruff check/format, variants guard и diff passed. Linux offscreen, временные
профили. Native/Windows/новая Nuitka-поставка/полный pytest не выполнялись.

## T30a2 — транзакционная установка Linux

57 passed (5,77 с): test_install_linux/install_launcher/desktop_variants/
release_inputs, /tmp/ritm-install-release-check.log. Все payloads синтетические;
профили как синтетические SQLite headers, так и настоящий TaskStore/GardenStore
с задачей и материалом. Файлы профиля совпадают до/после побайтно.
Проверены initial/retry/update, stable menu и реальный subprocess через launcher
(исполняется тестовый shell, не новый Nuitka binary), сохранность старой версии,
copy/registration/space/mode errors с рабочим прежним запуском, concurrent flock,
profile opened during copy, повреждения/внешние ссылки/лишние файлы,
попытка downgrade/миграции/чужой папки, explicit custom profile и запрет смены.
AST schema metadata parser не исполняет module code, boolean schema запрещена.
Ruff/format/diff и variants check passed. Prepare обоих (schemas 25/7, installer
included), Qt/assets и source smoke passed; последние filesystem-only изменения
installer покрыты targeted tests, не отдельной повторной компиляцией.

Не проверены: настоящий новый binary N→N+1, чистый Linux, Windows/native UI,
backup/миграции/health rollback, старый autostart, SIGKILL и физический power loss.
Реальные пользовательские профили не открывались. Файлы checks вне source folders.

## T30a1 — Linux menu launcher и full PNG fallback

40 tests passed (3,46 с), /tmp/ritm-launcher-acceptance.log: launcher + variants
+ compiler inputs. Проверены quoted Exec, пробелы/кириллица, сохранность профиля,
замена цели, удаление только ярлыка, чужие файлы и rollback при disk-full.
Synthetic compile branch проверяет доставку install_launcher.py в bundle.
Desktop-file-validate passed на реальном созданном временном entry.
Actual app --smoke-test с временными XDG: desktopFileName, installed SVG icon
и pixmap passed (/tmp/ritm-launcher-identity-final.log). Первая попытка выявила
пустую тему offscreen; app теперь умеет прочитать установленный SVG напрямую.

Full client companion/animation/desktop/guard: 19 passed (42,04 с),
/tmp/ritm-launcher-full-ui.log. Offline companion/animation/desktop: 17 passed
(40,64 с), /tmp/ritm-launcher-offline-ui.log. Эти прогоны выполнены до добавления
прямого fallback icon path; финальный source smoke обоих клиентов прошёл после.
По ответу пользователя из full исключены 3 JPG. Full wheel собран offline,
assets/pets отсутствует, все три animation manifests присутствуют.
Prepare обоих клиентов включает helper в frozen build-info; Qt/assets и isolated
smoke обоих passed. Последующие build/cache удалены из source folders.
Guard: 511 full / 487 offline; Ruff check/format и diff passed.
Native панель/закрепление, новая Nuitka-сборка/чистый Linux/Windows и полный
pytest не выполнялись. Реальные ярлыки/профили пользователя не менялись.

## Контроль двух desktop-комплектов

scripts/check_desktop_variants.py прошёл: 514 full / 487 offline runtime inputs.
tests/test_desktop_variants.py: 2 passed (0,44 с), в том числе обнаружение
забытого общего исправления и разрешённого отличия storage adapter.
Ruff check/format guard/test passed. Полный desktop source совпадает с корневым
runtime; поведение приложения этим переносом не менялось. Full prepare создал
551 файл, isolated Qt/resources/smoke passed; binary не компилировался.
Сервер/Windows/native UI не проверены; backend пока отсутствует.

## T30s — автономный исходный комплект

Результаты и границы: DESKTOP_SOURCE_AUDIT.md. Проверки запускались с
PYTHONPATH=Ritm-desktop/src и внешними temporary tests/profiles. Основной
набор 46 passed/4 sync deselected; expanded 124 passed/1 explicit capture
failed; offline UI recheck 15 passed/1 capture deselected. Wheel/Qt/smoke/
deploy dry-run/lock/import graph/точный file inventory прошли. Внутри
Ritm-desktop тесты и артефакты не хранить. Это не полный green pytest
и не проверка новой standalone-поставки на чистой ОС.

## T12b — удаление самостоятельных событий

30 ноября: tests/test_calendar_events.py — 9 passed (14,42 с),
/tmp/ritm-event-delete-tests.log. Сценарий реального QML: месячный календарь,
ночное событие, отмена, SQL-trigger failure с сохранением формы/записи,
повторное подтверждение, отсутствие всех частей в неделе/месяце и restart.
Storage: запрет удаления task block, устаревший expected, rollback при ошибке,
сохранность соседнего события/задачи/рабочего блока, повторное открытие базы.
Calendar blocks/drag/UI + sync block capture/prepare: 72 passed (26,71 с),
/tmp/ritm-event-delete-regression.log. Ruff check/format, qmllint CalendarPane,
diff --check passed. Временные профили, Linux offscreen/software.
Native UI/Windows/готовая сборка/полный pytest не проверялись этим шагом.

## T30p1 — ошибка metadata pycparser

Настоящий Nuitka --standalone --generate-c-only на минимальном main с
--include-distribution-metadata=pycparser воспроизводит пользовательский FATAL:
"without including related package pycparser" (/tmp/ritm-metadata-red.log).
Первый запуск диагностики остановился на PATH patchelf, второй — на недоступном
cache; с venv PATH и /tmp cache воспроизведена именно исходная ошибка.
Regression test проверяет реально созданный prepared spec: до правки 1 failed,
после весь tests/test_release_inputs.py: 34 passed (2,94 с). Ruff/format passed.
Полный dependency inventory сохранён; explicit compiler metadata только для SDK.
Новый prepare/deploy dry-run и isolated smoke passed. Настоящий Nuitka с
copilot+SDK metadata завершил --generate-c-only, exit 0,
/tmp/ritm-metadata-green.log. Это анализ и генерация C, не готовый бинарный файл.
Полная компиляция и переносимость не заявлены.

## T30p — подготовка компиляции, 29 ноября 2026

`.venv/bin/pytest tests/test_release_inputs.py -q`: 33 passed (0,47 с).
Проверены allowlist/manifest paths/symlinks, новые модули без регистрации,
хеши/лишние/пропущенные файлы/права, дрейф окружения, forbidden runtime payload,
сохранность старой поставки, mocked compile/dry-run/prepare/failure branches.
Ruff четырёх Python passed. Реальный prepare создал 551 файл;
check_prepared.py: Qt декодировал 359 изображений, 98 garden sprites,
три animation manifests и smoke с temporary profile вне checkout passed.
pyside6-deploy --dry-run сформировал команду Nuitka для всех 34 QML, exit 0.
Логи: /tmp/ritm-prepared-check.log, /tmp/ritm-compile-dryrun.log.
Некритичные Connections warnings smoke сохранены в логе. Реальный compiler/output,
чистый Linux/установка/Windows/сеть/аккаунты не проверялись этим шагом.
Полный pytest не повторялся: runtime source этим шагом не менялся.

## Проверка готовности desktop перед T31 — 29 ноября

Первичный full: 1789 passed / 27 failed (992,29 с),
/tmp/ritm-desktop-readiness-full.log — НЕ зелёный полный прогон.
20 failures требуют localhost: разрешённые fake повторы test_chatgpt 24 passed
(10,24 с), ollama_http 9 (4,63 с), google loopback 1 (0,20 с), media subscription 1
(0,54 с). Семь stale GUI/fixture failures: после обновления harness под compact
menu/lazy drawer, SaveFile close, sidebar и корректный v5 schema downgrade
41 garden/archive/export/month/Pomodoro passed (134,68 с),
/tmp/ritm-readiness-ui-verified.log; weekly 4 passed (6,08 с),
/tmp/ritm-readiness-statistics-recheck.log. Добавлен wide archive case; assertions
сохранности/20 favorites/read-only/restart сохранены. Полный запуск после этих
правок не повторялся; исходники приложения/production migrations не менялись.
Ruff src/tests/scripts, format 6 изменённых Python, qmllint всех 34 QML и diff passed.
Wheel 517 записей собран; проверка Qt PNG/проекции вне checkout passed.
DESKTOP_READINESS.md: T30/T30a не готовы, T31 не начинался. Windows/native/реальная
установка/аудит/замеры не проверены, тесты с временными профилями и подменами.


## Проверка GitHub Releases при запуске — T30b1

33 passed (35,65 с), /tmp/ritm-updates-acceptance.log: test_updates + test_task_ui.
Fake network покрывает versions/draft/prerelease/URL/skip/one-shot/status/TLS/
malformed/oversized/cancel; новый QML сценарий реально нажимает три кнопки.
Сеть/браузер подменены, temporary profiles. Ruff check/format 4 Python,
qmllint Main.qml и diff passed. Windows/native/manual/install не проверены.
UPDATES.md описывает публикацию; ни релиз, ни updater installer не выпускались.


## Третий блок — приёмка

Final expanded: 1122 passed/11 deselected (110,84 с),
/tmp/ritm-third-final-verified.log. Ruff check/format 19 Python и diff passed.

Новые tests/test_sync_inbound_lifecycle.py входят в test_sync_*.py: 46 новых lifecycle сценариев; focused с source/store/trash/outbox/prepare 125 passed (15,20 с), /tmp/ritm-third-provenance-final.log. 5 GUI Linux offscreen passed (39,21 с), /tmp/ritm-third-gui-final.log: calendar/backup/recurrence capture off/on/trash. Qmllint CalendarPane/DayTimeline passed, /tmp/ritm-third-qmllint.log. Native X11 попытка 3 failed (2,97 с): нет соединения с display :0, /tmp/ritm-third-native.log; не считать native проверкой. Windows/manual/full pytest не выполнялись. Contract/coverage: SYNC_BLOCK3_ACCEPTANCE.md.

## Local calendar archive storage — schema v24

Focused 80 passed/1 deselected (11,78 с), /tmp/ritm-calendar-archive-focused-final.log:
restart/backup visibility, remote stamps stripping only in copy, independent
archive vs root restore, stale epoch, rollback explicit restore, v23 migration;
existing incoming trash/restore/block capture regressions. Linux offscreen
calendar/backup GUI 2 passed (16,30 с), /tmp/ritm-calendar-archive-gui.log.
Expanded 1076 passed/11 deselected (103,68 с),
/tmp/ritm-calendar-archive-expanded.log. Ruff check/format 10 Python и diff passed. Windows/native/manual/full app
suite не проверены. Отдельный incoming delete resolver ещё не подключён.

## Incoming ordinary trash

Focused 60 passed/2 deselected (7,15 с), /tmp/ritm-incoming-trash-final-proof.log. Root/subtask/item archives, local restore/files, replay, SQL rollback/second-branch failure, mapped owner, own-effect epoch, stale node restore, phantom garden completion и calendar cascade/restore guards. Expanded 1071 passed/11 deselected (98,22 с), /tmp/ritm-incoming-trash-verified.log. GUI offscreen 3 passed (22,21 с), native X11 2 passed (15,05 с); логи /tmp/ritm-incoming-trash-gui.log и /tmp/ritm-incoming-trash-native.log. Ruff check/format 6 Python и diff passed. v6/v7/v8 synthetic fixtures исправлены; Windows/manual/full app suite не проверены.

## Изменение плана авторизации — 28 ноября 2026

Согласованный план — AUTH_PLAN.md; AUTH01–AUTH12 дополняют SYNC01–SYNC18,
SYNC01–SYNC03 заменены собственной регистрацией/recovery вместо Telegram-auth.
Это будущие критерии, сервер/GUI/Windows и сетевой вход этим шагом не проверены.
Проверка документационного шага: git diff --check, уникальность ID задач и
наличие локальных Markdown-ссылок в изменённых документах; код/схемы/зависимости
не меняются, тесты приложения не запускаются. Правовая приёмка отдельно T41p.

## Incoming storage: согласованность и atomic apply

Focused 71 passed (5,93 с), /tmp/ritm-inbound-store-final-focused.log. Expanded 1049 passed/9 GUI deselected (98,34 с), /tmp/ritm-inbound-store-expanded.log. WAL read race, protected dirty input, own ack vs pending, exact restart/replay, SQL rollback/cache/applied/presence, old completion no garden award, canonical link, reserved trash UUID, v22 migration и backup stripping. Offscreen backup+recurrence 3 passed (24,87 с), /tmp/ritm-inbound-store-gui.log. Ruff check/format 9 Python и diff passed. Windows/native/manual/full app suite не выполнялись.

## Inbound preview

Focused tests/test_sync_inbound.py: 30 passed (0,28 с), /tmp/ritm-inbound-preview-final.log. Bootstrap conflicts/pending protection/local history/role and category dependencies/global ownership и invalid snapshots. Expanded 1025 passed/9 GUI deselected (94,84 с), /tmp/ritm-inbound-preview-verified.log. Нет DB apply/UI/reward ledger; GUI/native/Windows/manual не запускались. Ruff check/format и diff passed.

## Второй блок: итоговая приёмка

SYNC_BLOCK2_ACCEPTANCE.md: proof focused 59 passed (19,04 с), /tmp/ritm-block2-proof.log. Offscreen GUI 6 passed (104,16 с), native X11 3 passed (28,24 с). Финальный expanded: **995 passed/9 GUI deselected (97,67 с)**,
/tmp/ritm-block2-verified.log. Ruff check/format шести Python и diff passed. GUI до последнего receipt-proof guard, сам guard проверен storage сценариями. Windows/manual/full app suite не выполнялись. Сеть и личный профиль не использованы.

## Calendar prepare loop

Focused 45 passed (6,93 с), /tmp/ritm-block-prepare-proof-focused.log: event retry/restart/new edit during pending, coalescing, parent ordering/mapping, retention caption/unknown/deleted root, 30-day boundary, policy return, ordinary cascade restore/foreign epoch conflict, global UUID ownership, DST/UTC, target effect proof и fault rollback. Expanded 938 passed/6 GUI deselected (81,93 с), /tmp/ritm-block-prepare-verified.log. Ruff check/format и diff passed. GUI/Windows/native/manual не проверялись, UI не менялся.

## M02 — слияние «Джунглей»

Сохранены dusk, независимая панель left/top, подробный GardenProgress и schema
v22/очередь. В новых сценариях сохранены jungle previews/анимации/персонаж.
Appearance+dusk+recurrence: 34 passed/1 failed (140,41 с),
/tmp/ritm-jungle-merge.log. Причина — ожидание четырёх пунктов меню вместо пяти
после появления регулярных задач. Обновлены count и keyboard offset;
повтор dusk 2 passed (33,84 с), /tmp/ritm-jungle-dusk-recheck.log.
Garden progress/runtime/planning/block capture: 59 passed/1 failed (157,92 с),
/tmp/ritm-jungle-regression.log. Legacy test из design ветки не учитывал panel
в настройках; добавлено ожидание сохранённого left. Повтор 1 passed (7,57 с),
/tmp/ritm-jungle-legacy-recheck.log. Все 95 целевых случаев прошли по совокупности;
единого итогового прогона 95 не заявляем. QML lint всех компонентов и отдельно
GardenProgress, Ruff check/format пяти Python и diff passed. Linux Qt offscreen;
Windows/native/manual не проверены, сеть и личный профиль не использованы.


## Calendar journal capture

Expanded 911 passed/6 deselected (76,33 с), /tmp/ritm-block-journal-expanded.log;
до четырёх дополнительных focused cases, отдельно пройдены в итоговых 13.
Ruff check/format и diff passed.

Focused 13 passed (1,91 с), /tmp/ritm-block-journal-final-focused.log: restart/no-op/suppression, task visibility, fault rollback create/edit/delete/restore, regular anchors/retirement guard, AI/mail receipt/idempotency, v21 migration и archive copy stripping. AI+planning 34 passed/2 deselected (4,21 с). GUI offscreen 3 passed (23,77 с), /tmp/ritm-block-journal-gui.log. Windows/native/manual не проверены.

## Category capture и calendar write-path audit

902 passed/6 GUI deselected (75,81 с), /tmp/ritm-catalog-capture-final-suite.log.
Focused category 13 passed (1,20 с): category-before-task, no-op, known/unknown
bootstrap, regular dependency, restart/suppression и атомарность category/task/
AI proposal при SQL/material errors. Current writer subset 71 passed/1 GUI
 deselected (3,85 с), /tmp/ritm-catalog-calendar-writers.log.
GUI offscreen 3 passed (23,94 с), native X11 3 passed (23,32 с),
/tmp/ritm-catalog-capture-gui.log и /tmp/ritm-catalog-capture-native.log.
Ruff check/format 5 Python и diff passed. Schema/deps прежние. Windows/ручной
осмотр/full app suite не выполнялись; сеть/личные профили не использовались.
Второй блок ещё в работе: календарный capture/AI audit далее.


## Первый блок очереди принят — 27 ноября

Приёмочные критерии и привязка к тестам: SYNC_BLOCK1_ACCEPTANCE.md.
Итоговый expanded DEVELOPMENT: **886 passed, 6 GUI deselected (73,77 с)**,
/tmp/ritm-block1-final-verified.log. Дополнительные завершающие current child
restore / skipped slot / raw ordinary full lifecycle: **3 passed (1,15 с)**,
/tmp/ritm-block1-extra-acceptance.log. Production code после общего прогона
не менялся. Тестовый fake response использует реальные pure validators и полный
SnapshotCollector; готовность реального сервера этим не доказывается.

GUI backup+regular offscreen **3 passed (24,45 с)**,
/tmp/ritm-block1-gui-ready.log; native X11 **3 passed (23,38 с)**,
/tmp/ritm-block1-native-ready.log. В первом native run был один early-click
repeatEnabled failure, isolated readiness probe его не воспроизвёл. GuiHarness
теперь ожидает exposed window и visible/enabled target; production UI не изменён.
Root cause первого transient сбоя не доказана, повторные проверки прошли.
Windows/ручной визуальный осмотр/full application suite не выполнялись.

Ruff check/format всех 19 изменённых Python файлов и git diff --check passed.
Секреты/личные профили/сеть/сервер не использовались. Schema v21/garden v7/deps
прежние; staged backup stripping/миграции/paired rollback входят в общий набор.
Далее второй блок category/calendar/AI capture; transport barrier сохраняется.

## Архив результатов предыдущих checkpointов

Числа и оговорки ниже отражают состояние в соответствующий момент; актуальная
приёмка первого блока приведена выше.


## Cached preparation + settled retirement

843 passed/6 GUI deselected (56,32 с), /tmp/ritm-cached-loop-final-suite.log:
весь sync и актуальный expanded DEVELOPMENT storage/backup/recurrence/domain.
Новые loop scenarios: реальные queue/cache + reopen после каждого из трёх offline
completion, конечные settled→idle/retirement; create→reschedule→stop; ordinary
capture; missing snapshot; pending/rejected head; receipt ahead of cache; stale
local day; outer transaction. Fault-injected retirement откатывает phase cleanup
и journal вместе, сохраняет tasks/lineage/immutable receipt. Отдельный coverage
regression: detach ack не покрывает последующий ordinary root_save.
Первый loop test нашёл преждевременное self mapping будущих canonical roots;
исправлено, итоговый набор зелёный. Ruff check/format 7 Python и diff passed.
GUI/Windows/полный application suite не повторялись: UI/схема/зависимости прежние.
Ни реальная сеть, ни личный профиль не использовались. Send barrier остаётся.


## Remote snapshot / tasks v21

Expanded DEVELOPMENT 830 passed/6 deselected (53,98 с), /tmp/ritm-snapshot-suite.log
до последних трёх counter guards. Финал sync 638 passed (27,38 с),
/tmp/ritm-snapshot-final-sync.log. Snapshot focused 13 passed (2,30 с): reopen→next
command from actual cached base, atomic receipt/mapping/cache rollback при write/
watermark/generation/conflict failures, graph/completeness, stale entity counters,
105 entities/multiple pages, corrupt cache, superseded operation, v20 migration,
backup stripping без очистки рабочего профиля. Старый v20 archive проверяется
в intents tests. Automated GUI backup+regular offscreen 3 passed (21,36 с), native
X11 3 passed (20,71 с), /tmp/ritm-snapshot-gui.log и /tmp/ritm-snapshot-native.log.
Ruff check/format 8 Python и diff passed. Windows/ручной осмотр/полный application
suite не выполнялись, реальная сеть/личные данные не использовались.


## Durable history / первый блок очереди

624 sync passed (25,58 с), /tmp/ritm-history-prepared-final.log. Шесть новых
history-prepared scenarios: три отдельные offline completion с reopen/retry/ack,
FIFO failure без частичного enqueue, prune ack без loop, persisted detach,
старый restore против нового remote delete, restore ack и последующий put.
Общие regular tests проверяют сохранность прежнего atomic prepare/rollback.
Ruff check/format 3 Python и diff passed. GUI/Windows/full application suite
не повторялись: UI/схема/зависимости прежние. Сеть/личные профили не использовались.
Первый блок ещё не завершён: baseline/effects/retirement/loop далее.


## Durable regular preparation / schema v20

Расширенный набор DEVELOPMENT: 809 passed/6 deselected (51,04 с),
/tmp/ritm-prepared-suite.log, до последних 3 focused cases и archive-v19 case.
Финал всего sync: 618 passed (24,13 с), /tmp/ritm-prepared-final-sync.log.
Focused prepared/intents: 25 passed (3,78 с). Проверены atomic enqueue/freeze,
retry/reopen, отсутствие преждевременных mappings, rollback receipt/mappings,
pending/rejected overlap, stale base, outer transaction, восстановление barrier,
v19 migration с frozen/facts, staged backup stripping и старый архив v19.
Automated GUI backup+regular offscreen 3 passed (23,46 с); native X11 3 passed
(20,86 с), /tmp/ritm-prepared-native-retry.log. Первая native попытка не смогла
подключиться к :0 в ограниченной среде; повтор с доступом к экрану прошёл.
Ruff check/format 8 Python и diff passed. Windows/ручной визуальный осмотр/полный
application suite не выполнялись. Сервер/реальная сеть/личный профиль не тронуты.


## Late offline delete

608 sync tests passed (22,23 с), /tmp/ritm-late-delete-suite.log. Focused 9 passed
(1,67 с) после дополнительной проверки полного snapshot: старое completion,
forget vacant target→close rule, сохранение history, известный live target
удаляется по своим counters, unknown/retention не выдают ложное подтверждение,
wrong kind/base отвергаются, immutable requests/receipts переживают reopen.
Ruff/diff passed. GUI/Windows/полный app suite не повторялись, сеть выключена.

## Late offline stop

599 passed (20,87 с), /tmp/ritm-offline-stop-final.log; focused 55 passed
(4,64 с). Проверены old completion→stop_offline, три эффекта с валидным full
snapshot, известная vacancy/неизвестный или занятый target, сохранение deadline
ordinary task и retention вместо фиктивного completion. Старое ожидание immediate
terminal_day_conflict заменено на preparatory completion put, затем тот же guard.
Ruff/diff passed; GUI/Windows/full application suite не повторялись.


## Transition chains / updated templates

593 sync tests passed (19,55 с), /tmp/ritm-chain-template-verified.log. Focused
50 passed (4,05 с). Обновлены ожидания blanket chain/template блокировки: теперь
проверяются два последовательных reschedule ack, promotion→reschedule и отсутствие
противоречивого blocked того же target. Rollover_updated кодируется и проходит
pure effects, сохраняя старое current в history неизменным; после ack planner
не повторяет команду. Ruff check/format 8 Python, diff passed. GUI/Windows/full
application suite/реальная сеть не повторялись, desktop goal не завершена.


## Promotion integration

592 sync tests passed (19,18 с), /tmp/ritm-promotion-final2.log. Focused до
последнего collision case: 108 passed (6,97 с). Новые tests проверяют task/history
→regular proposals, wire/effects/полный snapshot/ack, неизвестные/frozen/неверные
ack bases и коллизию rule/root. Первоначальный collision тест ожидал отказ на
effects, но codec правильно отвергает раньше; ожидание исправлено. Ruff check/
format 8 Python, diff passed. Полный app pytest/GUI/Windows/реальная сеть не
проверялись. Это прогресс активной цели, не завершённая desktop sync.


## Detach planner integration

586 sync tests passed (19,30 с), /tmp/ritm-detach-plan-verified.log. Focused
34 passed (6,38 с). Первая проверка обнаружила Occurrence validation для
незавершённой Task; исправлен тип mapping, итог зелёный. Ruff/diff passed.
GUI/Windows/полный application suite не повторялись. Цель desktop sync ещё
не завершена.


## Общий baseline локальной синхронизации, 27 ноября

777 passed, 6 GUI deselected (44,27 с), /tmp/ritm-desktop-sync-baseline.log.
Все test_sync_* вместе со storage/recurrence/backup/garden/focus/domain. Это
общая проверка текущего checkpoint, не готовность полного desktop exchange.
GUI/Windows/реальная сеть не запускались. Решение о новых remote garden rewards
зафиксировано в SPEC: один раз, без повторного начисления за bootstrap/retry.


## Detach checkpoint, 27 ноября

375 passed (4,89 с), /tmp/ritm-detach-check.log: test_sync_detach + codec/pages/operations/transitions/intents/outbox. Проверены root identity, wire roundtrip, snapshot с type_changed mark и ordinary root, неверные vacancy/base/epoch/root. Ruff check/format 6 Python, diff passed. Нет полного pytest/GUI/Windows/сети; planner integration ещё не готова.


## T41c5c2b1 — atomic reschedule, 27 ноября

Итоговый целевой набор DEVELOPMENT с test_sync_reschedule: **772 passed,
6 GUI deselected (47,39 с)**, /tmp/ritm-reschedule-suite.log. 18 новых проверок:
wire roundtrip и Receipt epoch+1, два эффекта одной revision/epoch с прежним
root и валидный full SnapshotCollector, отсутствие/неверный vacancy proof,
чужой root/узлы/неизменный schedule/неактуальный day/base, неверный receipt epoch/
тот же rule ID/обычный put с чужим payload ID. Проверены ack provenance против
похожего snapshot, неизвестная vacancy и frozen source обеих сторон, поздний
edit нового rule отдельным put на новом base, old completion→canonical rollover
→atomic reschedule, chain block без половины публикации, новый target tombstone
не переиспользуется. Storage enqueue/freeze/reopen/applied receipt сохраняют
байты и факты; old-target ack не выводит автоматически base нового target.

Обновлён прежний тест, ожидавший blanket atomic_schedule_change: простой
reschedule теперь допустим, compound chains по-прежнему blocked. Первый прогон
до обновления ожидания: 180 passed/1 failed. Затем current 25 passed (2,76 с),
focused reschedule/current 42 passed (4,19 с); наборы пересекаются. Финальный
общий прогон выше зелёный.

GUI regular/tasks capture off/on + backup: offscreen **5 passed (45,90 с)**,
/tmp/ritm-reschedule-gui.log; native Linux X11 **5 passed (44,59 с)**,
/tmp/ritm-reschedule-native.log. Это regression реальных окон, не реальный обмен
и не отдельный визуальный обзор. Ruff check/format 6 Python, diff passed.
Schemas v19/v7/dependencies прежние, миграции нет; расширен action неопубликованного
wire v1, старый строгий клиент должен отвергать неизвестный action. Full pytest/
Windows/Wayland/standalone/личный профиль/аккаунты/HTTP/server SQL/inbound/
релизный аудит не проверялись. Двухэффектный план пока не пишет настоящий сервер.

## T41c5c2a — current next-step proposals, 27 ноября

Первый полный целевой набор с test_sync_regular_plan: **753 passed, 6 GUI
deselected (45,58 с)**, /tmp/ritm-regular-plan-suite.log. Затем добавлен важный
случай первого delete existing rule после opt-in без предыдущего body snapshot;
финальный повтор — **754 passed, 6 GUI deselected (43,76 с)**,
/tmp/ritm-regular-plan-verified.log.

25 новых тестов: offline put completion→canonical latest rollover→unchanged,
поздняя правка нового экземпляра после rollover, root/child/item mapping по birth,
явное отсутствие/provenance для create, сохранение всех source facts, stop/delete
с null body и настоящим pure effect planner на подменных Receipt, prune/restore
без бесконечного повтора после ack markers, frozen/no mapping, общий due day,
waiting first day, atomic reschedule block обеих сторон, запрет серверного node
resurrection, changed intermediate template block, один BEGIN read-only prepare,
внешний transaction/unbound/generation/counters/дубли/limits, offline stop после
согласования current root и terminal_day_conflict при позднем reconnect.
Delete-only fact готовится только по known base и точному root map, без тела.
Старые history planner/DTO/storage/domain/backup проверки включены.
Focused набор до последнего случая — **54 passed (7,12 с)**, пересекается с
прежними тестами; /tmp/ritm-regular-plan-focused.log. Все pytest шага зелёные.

GUI regular/tasks capture off/on + backup: offscreen **5 passed (44,88 с)**,
/tmp/ritm-regular-plan-gui.log; native Linux X11 **5 passed (43,88 с)**,
/tmp/ritm-regular-plan-native.log. Это regression существующих окон, без нового UI
подключения и без отдельного визуального обзора. Последняя дополнительная правка
касается только pure delete preparation и проверяется финальным unit набором.
Ruff check/format пяти Python, diff passed. Tasks v19/garden v7/dependencies
прежние; миграции нет. Full pytest/Windows/Wayland/standalone/личный профиль/
аккаунты/HTTP/сервер/inbound/релизный аудит не проверялись. Compound/template
случаи явно blocked, durable enqueue/retire и transport ещё не реализованы.

## T41c5c1 — pure history proposals, 27 ноября

Итоговый целевой набор DEVELOPMENT с test_sync_history_plan: **729 passed,
6 GUI deselected (41,67 с)**, /tmp/ritm-history-plan-suite.log. 30 новых тестов
используют настоящие disposable TaskStore journals: три offline completion,
явное соответствие root/child/item UUID и сохранение дат/null, детерминированный
результат/неизменные байты source, proposals кодируются как кандидаты occurrence
Operation, unknown base/отсутствие mapping не выдумываются, current root/день/
сетка/ordinary root/чужая server history блокируют цель. Проверены retained и
user_deleted без возврата тела; явный restore с известным epoch, unchanged/put,
prune и restore даже при совпадении финального тела, delete без payload и без
неизвестного base, compound detach/promotion без половины перехода, frozen fact
без reprepare, несовпадение root, дубли/порядок/счётчики/generation, limits, skip
без фиктивной истории, запрет локального и серверного node resurrection.
Read-only TaskStore API: один BEGIN для binding/facts, нет writes/снятия barrier,
нет auto binding, внешний transaction не коммитится/не откатывается.

Первые новые pytest — 22 passed (3,59 с); focused после shared DTO/guards —
56 passed (6,82 с; пересекается с прежними tests). Все pytest шага зелёные.
GUI regular/tasks capture off/on + backup: offscreen **5 passed (46,98 с)**,
/tmp/ritm-history-plan-gui.log; native Linux X11 **5 passed (44,66 с)**,
/tmp/ritm-history-plan-native.log. Отдельного визуального обзора не было.
Ruff check/format четырёх Python, diff passed. Tasks v19/garden v7/dependencies
прежние; миграции нет. Full pytest/Windows/Wayland/standalone/личный профиль/
аккаунты/HTTP/сервер/inbound/релизный аудит не проверялись. Proposals не сохранены
в queue и не являются разрешением отправки/retire facts; полный resolver далее.

## T41c5b — history/detach/restore, 27 ноября

Итоговый целевой набор DEVELOPMENT с test_sync_history_capture: **699 passed,
6 GUI deselected (39,67 с)**, /tmp/ritm-history-verified.log. Новый отдельный
набор — **13 passed (1,80 с)**, /tmp/ritm-history-focused-final2.log. Проверены
history edit с исходной датой/stable slot ID, reopen/deadline detach с сохранением
root и активной серии, recomplete/restart остаётся ordinary в LocalData,
stop→edit→delete→restore→purge/запрет ID reuse, current restore без запуска серии,
history restore как occurrence, current subtree restore явным видом факта,
четыре post-insert failure rollback по полному SQL dump (включая membership/
lineage/trash/даты/garden event), suppression/off без detach, migration v18→19
rename/DDL rollback байт-в-байт, seq/JSON/anchor/frozen bytes/stop lineage,
backup/import очистка lineage только в staging, legacy archive v18. Дополнительно
paired failure проверяет исходные строки lineage, /tmp/ritm-history-pair-final.log.
Source trace исключает новую таблицу.

GUI regular capture off/on + tasks capture off/on + backup: offscreen
**5 passed (47,36 с)**, /tmp/ritm-history-gui-final.log; native Linux X11
**5 passed (46,93 с)**, /tmp/ritm-history-native.log. Regular capture-on сценарий
дополнен history rename/reopen/recomplete/delete/restore и новым процессом.
Отдельного визуального обзора не было. Первый новый unit: 10 passed/2 failed —
неверное имя history поля LocalData в тесте; GUI: 4 passed/1 failed — тест ожидал
обязательный repeatDays у ordinary detail, где поле отсутствует. Исправлены
ожидания; итоговые наборы зелёные. Ruff check/format 12 Python, diff passed.
Tasks v19/garden v7/dependencies прежние. Full pytest/Windows/Wayland/standalone/
личный профиль/аккаунты/HTTP/сервер/inbound/релизный аудит не проверялись.

## T41c5a — durable regular facts, 27 ноября

Итоговый целевой набор DEVELOPMENT с test_sync_regular_capture: **685 passed,
6 GUI deselected (35,69 с)**, /tmp/ritm-regular-capture-final.log. 17 новых проверок:
current create/edit/completion/prune, три последовательных offline завершения с
rollover/reopen, skip до последнего дня/waiting без backlog/дубликата, смена
расписания/ordinary promotion/одновременная правка+stop, delete без тела/локальная
корзина, failure после INSERT на шести путях с полным SQL dump rollback,
off/incoming/повторное включение, v17→18 DDL failure байт-в-байт, публичная копия/
import/source unchanged, corrupt facts без удаления, nested read без commit,
барьер send candidate при сохранении доступа к frozen bytes. Pair failure
проверяет также сохранность regular facts; legacy archive v17 добавлен.

Offscreen **22 passed (45,84 с)**, /tmp/ritm-regular-capture-gui-fixed.log:
17 новых logic + 5 GUI (regular capture off/on, backup, tasks capture off/on).
Native Linux X11 **5 GUI passed (42,77 с)**, /tmp/ritm-regular-capture-native.log.
Это автоматические сценарии окон; отдельного визуального обзора не было.
Первый новый logic прогон: 14 passed/1 failed — тест напрямую выставлял root
completion без дочерних отметок, заменён на корректный TaskService переход.
Первый GUI: 4 passed/1 failed — новый send guard случайно стоял и в list frozen;
исправлен, добавлена проверка доступности frozen при pending regular facts.
Итоговые наборы выше зелёные. Ruff check/format 14 Python, diff --check passed.
Tasks v18/garden v7, dependencies прежние. Полный pytest/Windows/Wayland/
самостоятельная сборка/личные профили/аккаунты/HTTP/сервер/inbound/релизный аудит
не проверялись. Факты не становятся готовыми сетевыми операциями.

## T41c4 — opt-in capture обычных задач, 27 ноября

Итоговый целевой набор DEVELOPMENT с test_sync_capture: **667 passed, 5 GUI
deselected (33,56 с)**, /tmp/ritm-sync-capture-verified.log. Новый отдельный
набор — 16 passed (1,47 с). Проверены opt-in/binding/default off/reopen, зависимости
create/put/prune/delete/restore, completion date, одинаковые writes без очереди,
retained/local-only history edit/reopen, purge без потери deleted UUID, rollback
дерева/дат/trash/garden event/queue/presence при enqueue failure, вложенный origin
guard/exception/другое connection, regular defer/rollover/stop, frozen bytes без
перезаписи, TaskService/subtree restore, запрет двойной записи legacy API,
ошибки initial-map без частичного включения, DDL v16→17 rollback байт-в-байт.
Копии очищают flag/presence в staging; исходник прежний, paired failure сохраняет
их вместе с frozen queue. Добавлен legacy archive v16. Source trace исключает
две новые таблицы. Остальные storage/domain/projection/codec проверки включены.

GUI task create/edit/subtasks/restart с capture off/on + backup/regular:
offscreen **4 passed (35,95 с)**, /tmp/ritm-sync-capture-gui.log; native Linux
X11 **4 passed (35,25 с)**, /tmp/ritm-sync-capture-native.log. Это автоматические
сценарии настоящих окон на синтетических данных, отдельного визуального обзора
не было. Ruff check/format 12 Python, diff --check passed. Tasks v17/garden v7.
Полный pytest/Windows/Wayland/standalone/реальный профиль/аккаунт/HTTP/сервер/
inbound/релизный аудит не проверялись. Никакого подключения от миграции нет.

## T41c3 — заморозка запросов и Receipt storage, 26 ноября

Первый новый набор **21 passed (1,94 с)**. После добавления отказов записи и
rollover guard полный целевой набор DEVELOPMENT: **650 passed, 5 GUI deselected
(31,62 с)**, /tmp/ritm-sync-outbox-verified.log. Проверены byte-for-byte freeze/
retry/reopen, Receipt association/counters/context/hash, identical/contradictory
receipts, rejected/pending/applied deps, transitive cross-target dependencies,
явный base/запрет rebase, FIFO/неподготовленная голова, две SQLite connections,
corrupt hash без удаления, DDL v15→16 rollback байт-в-байт, post-write failure
rollback freeze/receipt, noncanonical rollover pending без переписывания,
backup copy/import без outbox и paired failure rollback с frozen bytes.
Прежние source/queue/domain/legacy archives v9–15 включены. Все pytest шага зелёные.

GUI существующих backup/regular сценариев: offscreen **2 passed (12,90 с)**,
/tmp/ritm-sync-outbox-gui.log; native Linux X11 **2 passed (12,33 с)**,
/tmp/ritm-sync-outbox-native.log. Нового интерфейса подключения нет.
Ruff check/format девяти Python и git diff --check passed. Full suite/Windows/
Wayland/standalone/реальные аккаунты/сервер/сеть/релизный аудит не проверялись.
Tasks v16/garden v7, dependencies прежние. Проверка Receipt здесь не заменяет
TLS/auth/owner/server ledger; реальные transport/inbound ещё не подключены.

## T41c2 — source adapter и membership current, 26 ноября

Целевой набор DEVELOPMENT: **565 passed, 3 GUI deselected (26,24 с)**,
/tmp/ritm-sync-source-complete.log. Новые проверки: один WAL snapshot при writer
между tree/category/date reads, readonly/байты исходника неизменны, SQL trace
без trash/files/credentials/queue/garden/focus, skipped тело даже не читается,
waiting current/история/даты/null, неизвестные даты и явный выбор 50 без binding,
stop completed/current archive-restore ordinary, archive-restore старой истории,
reopen/history с ручным deadline, legacy orphan metadata без repair, nested txn/
restore guard, повреждённый day без echo/изменения. Остальные codec/queue/
recurrence/storage/backup/garden/domain проверки включены.

Regular GUI offscreen **1 passed (7,08 с)** /tmp/ritm-sync-source-gui.log;
native Linux X11 **1 passed (7,23 с)** /tmp/ritm-sync-source-native.log:
создание/смена дня/пропуск, управление, compact, off/on и новый процесс.
Ruff check/format 4 Python и diff passed. Полный набор/Windows/Wayland/релизная
сборка/личный профиль/сервер/сеть не проверялись. Схемы v15/v7/deps прежние.

Первый новый набор: 8 passed/1 failed — тест ожидал identity после permanent
purge; существующая очистка удаляет identity и блоки. Исправлено ожидание:
source не восстанавливает забытые UUID. Следующий общий прогон 564 passed/3
deselected (26,49 с); затем добавлен сценарий ручного deadline, итог выше.
Никакого автоматического capture/freeze/передачи/inbound не появилось. Legacy
orphan membership неоднозначна и не ремонтируется на read, см. SYNC_SOURCE.

## T41c1 — хранение intentions и безопасные локальные копии, 26 ноября

- Целевой набор DEVELOPMENT: **547 passed, 5 GUI deselected (25,54 с)**,
  /tmp/ritm-sync-storage-complete.log. Проверены unbound default/no implicit capture,
  binding/reopen/новый процесс, порядок/deps/ID retry/conflict/сохранение при смене
  контекста, две SQLite connections, corrupt deps без удаления, null delete payload,
  атомарность task/completion date/garden journal/queue, failures/mismatch/retry,
  v14→15/DDL rollback байт-в-байт/garden identity, legacy archives v9–15,
  archive copy privacy/свободные страницы/source untouched/foreign-key цепочка,
  restore вручную составленного v15 с metadata, paired restore и его rollback.
- GUI восстановления: offscreen **1 passed (7,00 с)**, /tmp/ritm-sync-storage-gui.log;
  native Linux X11 **1 passed (5,92 с)**, /tmp/ritm-sync-storage-native.log. Осмотрен
  снимок backup-restore.png: пояснение о повторном подключении и кнопки видны.
- Ruff check/format 11 Python, qmllint Main.qml, git diff --check passed.

До изменения v15 отдельные четыре legacy migration-теста уже падали на HEAD
581468f (4 failed, 0,78 с, /tmp/ritm-sync-storage-legacy-baseline.log): synthetic
старые версии оставляли более новые recurrence tables. Добавлен test-only
migration_support для правильного состава fixtures; production validation не
ослаблен, intentionally invalid DDL fixture сохранён.

Ранние отказы новых тестов: 8 passed/1 failed из-за вызова set_enabled до begin
источника сада (исправлена заготовка); расширенный набор 544 passed/2 failed —
seed возвращает исходный immutable Task до completion, а новые paired-тесты
сравнили его с реально выполненным. Теперь expected читается из seeded DB;
финальный зелёный прогон выше. Первый широкий прогон до новых paired-проверок:
542 passed/5 deselected (24,15 с).

Настоящий пользовательский профиль/аккаунт/сеть/сервер не использовались.
Windows/Wayland/standalone/full suite/релизный аудит не проверялись. Схема tasks
v15, garden v7, зависимости прежние. Авто-capture/замороженная outbox/receipt/
inbox/транспорт/серверный owner/auth и SYNC01–SYNC18 ещё не реализованы целиком.

## T41b3 — проекция и ограниченное облачное хранение, 26 ноября

Новый отдельный набор сначала **19 passed (0,25 с)**. После дополнений общий
целевой набор команды DEVELOPMENT: **485 passed, 1 GUI deselected (3,66 с)**,
/tmp/ritm-sync-retention-final.log. Проверены 50 ordinary+occurrence суммарно,
все active, более 50 completed current templates/будущий regular, отсутствие
дубля plain Task, skipped/deleted/связанные блоки, неизвестные даты и явный
выбор без выдумывания timestamp, ID/body/duplicate validation, минимальная
подпись без старого description, inclusive cutoff/микросекунда/offset/future/
пересечения, серверный порядок независимо от revision/date, marks/epoch,
неизменность входа, повторный no-op, reopen/caption clearing, stable ties.

Все запуски тестов этого шага зелёные. Ruff check/format двух Python и diff
passed. Проверки pure, без настоящего профиля/сервера/сети. GUI/Windows/SQL-
миграция/пакетирование не запускались: runtime ничего не импортирует, schemas
v14/v7/dependencies прежние. Source adapter/реальная очередь/cleanup WAL/
server owner/order/apply/SYNC01–SYNC18 не проверены и не реализованы этим шагом.

## T41b2b3 — история/общий пояс/связанные эффекты, 26 ноября

Команда DEVELOPMENT: **462 passed, 1 GUI deselected (3,45 с)**,
/tmp/ritm-sync-effects-verified.log. Новый test_sync_transitions: общий день
Moscow/UTC на границе суток, DST/Berlin, naive/неизвестный пояс без fallback,
стабильный history ID, дата слота отдельно от поздней completion, null-date,
rollover completed/skip, stop/delete, повторяемость без изменения before,
точный CAS/epoch, чужой template/серверный день, rejected receipt без эффектов,
новые entity types/marks/prune/history граф/дубли/один пояс/активная сетка.
12 entity-векторов и 4 страницы; новый regular_history прошёл полный Collector.
Включены прежние ops/pages/codec/regular/domain проверки.

Первый совместимый прогон: 355 passed/1 failed — старый тест полного regular-
снимка не включал теперь обязательный общий calendar_settings. Пример расширен;
после этого 459 passed, затем дополнительные prune/repeat проверки: 462 passed.
Ruff check/format шести Python и diff passed. GUI/Windows/сервер/сеть/личный
профиль не запускались, pure код не подключён к приложению. Схемы tasks v14/
garden v7 и dependencies прежние. Не проверены реальные ledger/SQL-CAS/owner/
offline очередь/применение/синхронизация двух устройств/SYNC01–SYNC18.

## T41b2b2 — полный снимок страницами, 26 ноября

Команда DEVELOPMENT: **431 passed, 1 GUI deselected (3,23 с)**,
/tmp/ritm-sync-pages-verified.log. Новые проверки: полная/пустая цепочка,
невозможность finish до конца, неверные server/read/revision/total/offset/
cursor, цикл/повтор/перестановка/страница после завершения, постоянный отказ
испорченного staging, лимиты страницы/суммарной памяти, tombstone revision/epoch,
дубли current regular/task/удалённого, категории/блоки/архивная подпись,
строгие поля/JSON/UTF-8/версии. Три канонических примера; прежние операции/
квитанции/сущности и domain-наборы включены после переноса JSON boundary.

Первый прогон: 352 passed/2 failed. В цепочку попали два независимых исходных
календарных вектора с одинаковым UUID, что правильно отверг Collector.
Для нового примера назначен отдельный UUID второго блока, старые entity-
примеры не менялись; финальный прогон выше. Ruff check/format 4 Python и diff
passed. GUI/Windows/сервер/личный профиль/сеть не запускались: чистые функции
не подключены к приложению. Нет миграций/dependencies. Не проверено реальное
применение/старые ревизии inbox/owner/серверная пагинация/SYNC01–SYNC18.

## T41b2b1 — операции и подтверждения, 26 ноября

Команда DEVELOPMENT: **384 passed, 1 GUI deselected (3,15 с)**,
/tmp/ritm-sync-ops-verified.log. Новый набор операций: roundtrip всех типов/
create/put/restore, delete без тела, stop regular, prune оставшегося дерева,
рост барьера, hash/op/device/server/revision mismatch, изменённый payload при
прежнем op_id, фиксированные rejection-коды, неверные числа/UUID/ключи/JSON/
размер, точность >2^53; детерминированный rollover/пустые отметки/дни/новый root.
8 синтетических JSON (4 пары): канонические байты и связь каждой квитанции
с исходным запросом. Прежние entity/recurrence/domain тесты включены.

Первый отдельный набор: 98 passed (0,30 с). После добавления prune общий
прогон 383 passed/1 failed: тест вручную удалил ветку, оставив вес 40,25 вместо
100, что правильно отверг старый кодек. Тест использует доменное remove_subtask;
финальный прогон выше. Ruff check/format двух Python и diff passed.
GUI/Windows/сеть/профиль/сервер не проверялись: новые pure функции пока не
используются приложением. Нет миграций/dependencies. Фактический replay/CAS/
изоляция/пагинация/двухустройственный rollover и SYNC01–SYNC18 не проверены.

## T41b2a — регулярность в формате обмена, 26 ноября

Команда DEVELOPMENT: **279 passed, 1 deselected (2,74 с)**, журнал
/tmp/ritm-sync-regular-final.log. Новый tests/test_sync_recurrence.py проверяет
якорь/кратность календарного интервала, bool/float/строки вместо integer,
неверные/отсутствующие/неизвестные поля на пяти уровнях, deadline, коллизии UUID
правила с деревом, будущий старт, завершённый current без выдуманной даты,
типизированный encode, дубликаты JSON-ключей, отсутствие текста в stop/repr.
10 векторов побайтово roundtrip, прежние восемь неизменны; точность >2^53 и
микросекунды, domain recurrence/weights/completion/calendar включены в набор.

Первый прогон: 210 passed/1 failed/1 deselected — неверно записанный ожидаемый
заголовок синтетического примера в новом тесте, исправлен. Финальный набор выше.
Ruff check/format двух Python и diff passed. GUI/Windows/реальные пользователи/
сервер не проверялись; новый чистый кодек не используется приложением. Нет
миграций/сетевых запросов/зависимостей; реальный rollover двух клиентов и
SYNC01–SYNC18 не объявляются пройденными.

## RPT01 — регулярные задачи, 26 ноября

- `pytest -q tests/test_recurrence.py tests/test_sqlite_store.py tests/test_profile_backup.py tests/test_backup.py tests/test_task_completion.py`: **63 passed (37,65 с)**, журнал /tmp/ritm-repeat-final-all.log. Расписание по дням, длинный пропуск/один актуальный повтор, отсутствие просрочки/корзины, новые UUID/сброс дерева, история completed, будущий старт/отключение, удаление/восстановление, миграция v13 с прежней garden identity, откат транзакции, backup v14/совместимость v13, существующие проверки storage/completion/backup.
- `pytest -q tests/test_garden_runtime.py -k 'not gui'`: **12 passed, 6 deselected (2,26 с)**, /tmp/ritm-repeat-garden.log.
- Новый GUI-сценарий создаёт интервал 3, проверяет отказ 0, завершение/переход дня/пропуск, отсутствие overdue, список расписаний и новый процесс. После расширения компактным окном 640×480 и отключением/включением: **1 passed (6,81 с)** offscreen, /tmp/ritm-repeat-compact.log. Native Linux X11 — **1 passed (6,70 с)** с дополнительной проверкой сохранения категории при редактировании, /tmp/ritm-repeat-native-category.log; ранний native до расширения — 1 passed (5,54 с).
- Первоначальный GUI-тест: 7 passed/1 failed из-за сравнения числа всех задач с отфильтрованным списком активных; исправлен тест, история проверяется в общем снимке. Затем GUI 1 passed (5,56 с), полный целевой набор 63 passed. Первая дополнительная команда ошибочно указала отсутствующий test_task_list.py: тесты не запускались; повторён существующий garden_runtime.
- Ruff check/format семи Python, qmllint Main.qml, git diff --check passed. Осмотрен native-снимок формы; нижние поля доступны прокруткой. Тесты используют временные профили, без личной базы/сетевых запросов. Full suite, Windows/Wayland/самостоятельная сборка не проверялись. Tasks schema v14, garden v7, зависимости прежние.

## UI01 — независимые тема и панель, 26 ноября

- Настройки: 20 passed, 2 deselected (0,32 с), tests/test_appearance.py -k 'not qml'. Все 6 ключей тем × 2 панели, сохранение при смене темы/масштаба, отказ неверного значения без перезаписи, загрузка старых файлов с сохранением прежнего расположения.
- Offscreen: общий прогон 23 passed/1 failed (127,25 с). Пройдены обе QML-проверки test_appearance, включая матрицу 6×2, переходы задачи/календарь, компактное окно 640×480/150%, масштаб/клавиатуру/перезапуск. Единственный отказ — устаревшее ожидание автоматической смены панели в ui_dusk_scenario. После явного выбора left/top повтор tests/test_dusk.py: **2 passed (29,92 с)**. Таким образом все 24 случая проверены по совокупности, единого зелёного прогона 24 не заявляем.
- Native Linux X11: test_qml_appearance[theme-and-restart] — **1 passed (43,92 с)**. Проверены все темы с обеими панелями, настройки/навигация/масштаб и новый процесс. Временный профиль, без личных данных/сети. Логи /tmp/ritm-panels-{final,dusk-fixed,native,settings}.log.
- Осмотрены снимки Сумерки/слева, Светлая/сверху, Джунгли/слева: текст/навигация/контент видны. Ruff check/format 9 Python, qmllint Main.qml и git diff --check passed.
- Первый промежуточный прогон: 5 passed/1 failed с тем же устаревшим ожиданием; тест адаптирован к новому требованию. Полный набор, Windows/Wayland и упаковка не проверялись. Схемы БД/зависимости/пользовательский профиль не менялись.

## T41b1 — сущности синхронизации, 26 ноября

Команда из DEVELOPMENT: **215 passed in 1.99s**, журнал
`/tmp/ritm-t41b1-final-compatible.log`. Проверены 8 синтетических JSON-примеров,
числа >2^53, микросекунды/UTC, автоматические и ручные веса, согласованность
дерева, отсутствие полей вложений/корзины/секретов, неизвестные/повторные ключи,
неверные типы/версии/UUID/даты/лимит размера, удаления без текста.
Первый прогон: 138 passed/1 failed из-за создания NaN-веса, которое уже отвергает
доменный конструктор; исправлен тест, проверка NaN во входном JSON сохранена.
Промежуточный прогон: 212 passed; после совместимости с null-весами — 215.
Это не выполнение всех SYNC01–SYNC18: сеть/вход/изоляция/retention ещё не реализованы.
GUI, Windows, реальный сервер и пользовательский профиль не проверялись:
новый модуль пока не подключён к приложению. Схемы БД и зависимости не менялись.

## T41a2/T41a3 — минимальный доступ и хранение, 26 ноября

Пользователь принял три основных решения, затем выбрал 50 завершённых корней,
последний месяц календаря (30 суток), локальную корзину и отсутствие серверных
копий. Запрошены логин/пароль Ритма через Mini App и регенерация, без телефона/
email/пароля Telegram. Схема/план обновлены, исходный код не менялся.

Документ сверён с текущим task_completion_dates/list_completion_dates и
_write_task: даты завершения уже есть отдельно от Task; неизвестную дату
при первичном отборе не выдумывать. Проверены уникальные T41 ID, 18 будущих
SYNC-сценариев, существование источников и согласованность 50/30/отсутствия
облачной корзины/серверных копий, Markdown-fences, git diff --check.
Прочитаны официальные Telegram WebAppUser, OWASP Password Storage/Argon2id
и SQLite VACUUM; ссылки в SYNC_PROTOCOL. Это проверка проектных документов,
не работающая регистрация, не замер размера/безопасности сервера и не аудит.
Сценарии SYNC01–SYNC18 ещё не выполнены. Runtime/GUI/БД/Windows не проверялись:
код/данные/зависимости не менялись, настоящие пользователи/пароли не создавались.

## T41a1 — проверка проектного предложения, 26 ноября

Документы SYNC_PROTOCOL/GLOSSARY сверены с S16/TASKS и текущими Task/Subtask/
WorkBlock, storage/codec.py, archive_node/restore_entry и связями календаря.
Исследованы официальные Telegram initData/auth_date/initDataUnsafe, OWASP
Session Management и FastAPI deployment; источники приведены в предложении.
Проверены уникальность новых ID задач/сценариев, наличие локальных ссылок и
чётное число Markdown-fence, git diff --check. Это проверка документации.
SYNC01–SYNC14 — будущая матрица, не пройденные тесты. Runtime/БД/зависимости
не менялись; pytest/GUI/Windows/реальная авторизация/аудит не запускались.
Сервер/бот/репозиторий/учётные данные/размещение не создавались.

## T40d2 — панель локальных моделей, 26 ноября

- Исходный набор `tests/test_ollama*.py tests/test_copilot*.py tests/test_chatgpt.py tests/test_assistant_prompt.py tests/test_assistant_drafts.py tests/test_file_context.py tests/test_task_updates.py` содержит 182 случая. Первый запуск прерван SIGTERM (143) без итогового отчёта, /tmp/ritm-t40d2-regression.log; причина не установлена.
- Все случаи затем проверены отдельными завершёнными частями: `tests/test_ollama*.py tests/test_copilot*.py` — **92 passed (18,33 с)**, /tmp/ritm-t40d2-connections.log; `tests/test_chatgpt.py::test_connection_gui_with_fake_account` — **1 passed (5,56 с)**, /tmp/ritm-t40d2-chatgpt-gui.log; остальные пять файлов с `-k 'not test_connection_gui_with_fake_account'` — **89 passed, 1 deselected (27,22 с)**, /tmp/ritm-t40d2-context.log. Все 182 прошли по совокупности, единый законченный запуск не утверждается.
- Новый `tests/test_ollama_ui.py`: отдельно **1 passed (6,32 с)**, /tmp/ritm-t40d2-gui.log; native xcb **1 passed (6,62 с)**, /tmp/ritm-t40d2-native.log. Реальные QML-контролы, fake-транспорт: на старте нет запросов, список не отправляет задачи, облачная запись скрыта; отказ сервера/отмена, явная активация, черновик без записи, отдельный scope/метка, смена модели и ChatGPT, отмена сохраняет выбор, неактивное отключение сохраняет провайдера, исчезнувшая модель отключена с сообщением, закрытие ожидающей операции. В «Космосе» при 640×480/150% нажатиями проверены отключение/список/активация, снимок осмотрен.
- Ruff check/format 4 Python-файлов, qmllint LocalModelPane/ConnectionPane/AssistantDialog и diff passed. Временные профили/подменные серверы, без настоящей Ollama/генерации/CLI-входа/платных запросов. Windows и standalone не проверялись. Схемы/зависимости прежние; выпускной аудит не выполнялся.

## M01 — слияние дизайна «Космос», 26 ноября

- `tests/test_appearance.py tests/test_focus_stability.py tests/test_garden_progress.py tests/test_garden_archive_ui.py tests/test_copilot_ui.py`: 15 passed/1 failed (163,50 с), /tmp/ritm-space-merge-tests.log. Единственный отказ — gardenProgressButton отсутствует в неактивном Loader: общая боковая панель «Мяты» переводит сад в компактную раскладку. Тест теперь использует видимую gardenProgressWhenOff. Повтор `tests/test_garden_progress.py`: 4 passed (38,55 с), /tmp/ritm-space-merge-progress-retry.log. Подробное окно достижений сохранено, не заменено старой краткой версией из дизайна.
- `tests/test_dusk.py tests/test_task_navigation.py tests/test_planning.py`: 42 passed/1 failed (63,20 с), /tmp/ritm-space-merge-navigation.log. Старый тест Dusk искал graphiteSidebar вместо нового workspaceSidebar. После согласования имени `tests/test_dusk.py`: 2 passed (28,31 с), /tmp/ritm-space-merge-dusk-retry.log. Все 59 исходных случаев пройдены по совокупности, единый повтор всего набора не выполнялся.
- Native Linux xcb `tests/test_appearance.py::test_qml_appearance[theme-and-restart]`: 1 passed (19,34 с), /tmp/ritm-space-merge-native.log. Проверены переключение/сохранение, эффекты «Обсерватории» и уменьшение движения. Осмотрен observatory-saucer.png во временном профиле теста. Текущий Windows не проверялся.
- Дополнительный TaskController/QGuiApplication с временным профилем без сада/достижения space: выбор space, dusk, light, dark при 125% passed; никаких наград не начислялось. Это проверка временного preview-исключения, не изменение экономики.
- qmllint всех src/ritm/qml/*.qml без сообщений; Ruff check/format затронутых Python, diff/маркеры конфликтов passed. Новый runtime-код интеграций ИИ не менялся, реальные аккаунты/платные запросы/профиль не использовались. Full pytest и упаковка не повторялись. Результаты DR05–DR11 ниже относятся к исходной дизайн-ветке.

## T40d1 — локальный адаптер Ollama, 25 ноября

- `.venv/bin/pytest -q tests/test_ollama.py tests/test_ollama_http.py tests/test_assistant_prompt.py tests/test_file_context.py tests/test_task_updates.py`: **79 passed (23,14 с)**; /tmp/ritm-t40d1-final-timeout.log. До уточнения сообщения socket-timeout тот же набор 79 passed (23,42 с), /tmp/ritm-t40d1-final.log; первоначальные fake-тесты 32 passed (0,05 с).
- Пять операций с общим контекстом; результат разбирается прежним парсером в черновик. Нет инструментов/ключей/автозагрузки модели. Перед задачей проверяются remote_host/remote_model/:cloud, формат и completion; remote/embedding/повреждённые метаданные не получают prompt. Проверены неполный/слишком большой/чужой/инструментальный ответ, отмена до запроса/после show и фильтр списка.
- Loopback HTTP-сервер: proxy/OLLAMA_API_KEY из окружения не используются, redirect не выполняется; отказ повреждённого/слишком большого JSON. Отмена и timeout отдельно при ожидании заголовков и HTTP/1.0 тела возвращаются меньше чем за секунду, поток чтения завершён. Установленная Ollama и настоящая модель не используются.
- Ruff check/format трёх Python-файлов и diff passed. Схемы/зависимости/lock и UI прежние. Windows, настоящий сервер/инференс, GUI выбора локальной модели не проверялись (панель остаётся T40d2). Сетевые проверки работали только с подменным локальным сервером.

## T40b2 — вход/выбор Copilot, 25 ноября

- `.venv/bin/pytest -q tests/test_copilot*.py tests/test_chatgpt.py tests/test_assistant_prompt.py tests/test_assistant_drafts.py tests/test_file_context.py tests/test_task_updates.py`: **140 passed (39,11 с)**; /tmp/ritm-t40b2-final.log. Первый прогон 137 passed/2 failed (40,38 с), /tmp/ritm-t40b2-regression.log: TypeError новой панели при connection=None в assistant/file-context GUI. Исправлены null bindings, полный набор повторён и пройден.
- Вход на fake CLI: официальный login argv/изолированный home/gh, только код из ожидаемой строки; stdin DEVNULL, отмена/таймаут завершают дочерний процесс; ошибка не передаёт сырой вывод. SDK discovery без create/send, фильтр disabled-моделей, локальное отключение, файлы Copilot не входят в backup. SDK constructor подтверждает настройки без запуска.
- GUI: вход/отмена/ошибка/код/модели, явная активация, текстовый черновик без записи задачи, разные provider/model scopes и метки, возврат к ChatGPT/демо, восстановление, закрытие во время входа. После полного набора GUI дополнен проверками неактивного ChatGPT и отсутствующей optional-зависимости: **1 passed (5,42 с)**, /tmp/ritm-t40b2-gui-final.log. Native Linux xcb: первоначально **1 passed (5,04 с)**, затем расширенный сценарий **1 passed (5,39 с)**, /tmp/ritm-t40b2-native-final.log. Дополнительно реальные нажатия отключения/восстановления/активации при 640×480/150%: offscreen 1 passed (6,07 с), native xcb 1 passed (5,92 с), /tmp/ritm-t40b2-narrow-actions.log и /tmp/ritm-t40b2-native-narrow.log. Скриншот во временном профиле осмотрен.
- Настоящий bundled CLI 1.0.2 в отдельном temp-профиле, use_logged_in_user=False: start/auth status=false/force_stop/loop exit passed; /tmp/ritm-t40b2-probe-host.log. Ни login, ни list_models, ни generate не вызывались. Его --help/login --help подтвердили COPILOT_HOME/config-dir, disable-builtin-mcps/no-custom-instructions и login без --device-code (этого флага у закреплённой версии нет).
- Ограниченная среда: probe таймаутился на start и зависал при shutdown_default_executor. Минимальный `asyncio.run(asyncio.to_thread(lambda: 1))` без SDK также timeout за 4 с; тот же пример и probe в обычной среде passed. Это ограничение среды, не исправление SDK в приложении. Зависший созданный нами probe завершён адресно; диагностические сценарии не включены в репозиторий.
- Ruff check/format девяти Python-файлов, qmllint четырёх QML, diff и ignore двух путей copilot-cli passed. Dependencies/lock/схемы БД прежние. Реальный OAuth/модель/квоты, Windows, standalone и аудит R02 не выполнялись.

## T40b1 — адаптер Copilot, 25 ноября

- Финальный набор `.venv/bin/pytest -q tests/test_copilot.py tests/test_copilot_sdk.py tests/test_assistant_prompt.py tests/test_file_context.py tests/test_task_updates.py`: **77 passed (20,72 с)**, /tmp/ritm-t40b1-regression.log.
- Отмена/таймаут на start/auth/create/send; отказ входа до отправки; ошибка каждого этапа; cleanup/force_stop при ошибке или таймауте; пустой/слишком большой ответ; бинарный или уже отменённый запрос не создаёт клиента; неверная/отсутствующая optional SDK и параметры; контекст пяти операций, разбор в черновик, исключение ambient-токенов.
- Установленный SDK 0.1.32 сериализует ограниченную сессию через stub JSON-RPC: пустой availableTools, requestPermission/hooks, replace systemMessage, model, configDir/workingDirectory, infiniteSessions disabled. Никаких CLI-процессов, настоящего входа, запросов к модели и личного профиля.
- Первые fake-тесты: 28 passed (0,91 с), затем fake/SDK/prompt: 45 passed (1,16 с); после параметризации проверки версии и расширения регрессии — финальные 77 выше. Ruff check/format трёх Python-файлов и git diff --check passed.
- uv add закрепил optional dependency; offline sync extra copilot прошёл. Он убрал четыре невыбранных инструмента packaging; группа восстановлена отдельным sync (результат STATUS). Windows, ручной UI, настоящий CLI/вход/квоты не проверялись. Это не аудит безопасности и не готовый пункт T40b целиком.

## T40a — общий контекст помощника, 25 ноября

- `.venv/bin/pytest -q tests/test_assistant_prompt.py tests/test_file_context.py tests/test_media.py tests/test_skills.py tests/test_planning.py tests/test_task_updates.py tests/test_mail_assistant.py`: 95 passed / 2 failed, 65,07 с; /tmp/ritm-t40a-tests.log.
- Отказы: запрет socket в тесте inline-вложений и недоступная assistantGenerate в GUI media. Повтор этих двух тестов с доступом к локальному подменному серверу: 2 passed, 11,79 с; /tmp/ritm-t40a-media-retry.log. Причина первого GUI-отказа отдельно не установлена; приложение/GUI-тест ради него не менялись.
- `tests/test_chatgpt.py`: 24 passed, 6,36 с; /tmp/ritm-t40a-chatgpt.log. Всего 121 сценарий пройден по совокупности; повтор одного и того же набора целиком не выполнялся.
- Новые 7 случаев: пять операций через общий builder/ChatGPT, свежий снимок и отсутствие active_tasks вне update, история/материалы остаются JSON-данными. Дополнительно сравнение prompt/instructions старого HEAD и нового адаптера: 5 операций совпали.
- Ruff check/format пяти Python-файлов и diff passed. Подменные адаптеры/временные профили, без настоящего входа и платных запросов. Windows, ручная GUI-проверка и новые провайдеры не проверялись; это не аудит безопасности.


## T39e3 — экспорт сада, 25 ноября

- Первые 14 сценариев без GUI: **14 passed (0,76 с)**,
  /tmp/ritm-t39e3-export-unit.log. Проверены полная геометрия/прозрачный отступ/
  целочисленный 2× PNG (пустое поле, сакура на границе, декор/растение),
  повторяемые байты, встроенные PNG/JSON/контрольные суммы HTML после переноса
  в другую папку, отсутствие внешних ссылок и исполняемых скриптов.
  Ошибки render/fsync/replace для обоих форматов сохраняют прежний файл и
  очищают временный; неподходящее расширение отклоняется, проверены успешная
  замена и отсутствующая папка.
- Итоговые новые проверки: **15 passed (14,67 с)**,
  /tmp/ritm-t39e3-export-settled.log. GUI использует настоящее меню/Qt Quick
  SaveFile, ввод Unicode/#/пробелов, отмену/недействительный токен, добавление
  суффикса и смену месяца/обновление календаря при открытом окне. HTML
  остаётся декабрьским после перехода UI в январь. Хеши tasks.sqlite3 и
  garden.sqlite3 до/после экспорта совпадают. Отклонены запись в tasks.sqlite3
  и HTTP URL. При занятости вместо молчаливого пропуска даётся сообщение.
- Linux xcb: окончательный GUI **1 passed (9,43 с)**,
  /tmp/ritm-t39e3-native-settled.log. Ранее 1 passed (8,70 с), после расширения
  меню 1 passed (9,28 с), /tmp/ritm-t39e3-native*.log. Осмотрены меню и окно
  640×480/150%, полные названия HTML/PNG помещаются. Применён Qt Quick picker,
  системные GTK/Windows/macOS-диалоги отдельно не проверены.
- Расширенный `tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py
  tests/test_focus_stability.py`: **306 passed, 1 failed (330,23 с)**,
  /tmp/ritm-t39e3-final.log. Единственный отказ — сравнение controller.error в
  новом GUI после неподходящего расширения. Ожидание bool(error) подтвердило:
  ошибка появилась и затем очистилась. Временный trace/управляемый _on_tick
  воспроизвёл порядок garden_export (ошибка) → refresh (успех),
  /tmp/ritm-t39e3-date-probe.log. Смена тестового времени на 32 дня запускает
  обычный календарный refresh; тест теперь ждёт calendar.today и idle до
  следующей проверки ошибки. Runtime ради этого отказа не менялся. Все 307
  случаев прошли по совокупности; отладочные функции/принудительный tick
  удалены. Контрольный прогон самого экспорта — 15 passed выше.

Первые заготовки SaveFile меняли selectedFile/text программно: Qt picker
при accept читал фактическое поле имени и сохранял предложенное имя. Тест
переведён на ввод через IME и Ctrl+A именно в окне поля (сохранение Clipboard
не затрагивается); Unicode и суффикс после этого проверены. Эти исходные
отказы не выдаются за сбои кодека/записи.

Автономная демо-страница осмотрена сверху/снизу в Qt WebEngine с выключенными
JavascriptEnabled/LocalContentCanAccessRemoteUrls; профиль off-the-record,
локальный файл, без отключения sandbox. PNG также осмотрен. Синтетические
артефакты: artifacts/garden-export-t39e3/demo.html, demo.png, browser-preview*.png
и garden-export-narrow.png. Это не личные данные пользователя.

Офлайн uv build с пустым /tmp-кешем сначала не нашёл hatchling. Проверена
сборка PEP517 backend из уже существующих локальных пакетов, затем итоговый
`UV_CACHE_DIR=/home/slava/.cache/uv uv build --offline --wheel --out-dir /tmp/ritm-t39e3-wheel-final`
завершился успешно. Предупреждение packaging о registry не помешало offline
сборке; сеть/dependencies проекта не использовались/не менялись. Код нового
модуля и QML побайтно совпадают с wheel. Извлечённый пакет из другой папки
успешно экспортировал HTML и PNG со встроенными assets, /tmp/ritm-t39e3-wheel-final.
Это не standalone/Nuitka.

Ruff check/format --check: 220 файлов passed; qmllint всех QML без
предупреждений (/tmp/ritm-t39e3-qmllint.log пуст), diff passed. Схемы v13/v7
прежние. Основной профиль/аккаунты не открывались; Windows/Wayland, весь pytest
проекта и системные SaveFile отдельно не запускались. Финальная локальная
доводка после расширенного набора — только ширина/позиция меню, проверена
native выше. T39e завершён; отсутствующий косметический эффект S16 выделен T39f.

## T39e2b — просмотр архива, 25 ноября

- Метаданные + три GUI-сценария tests/test_garden_archive_ui.py:
  окончательный offscreen-набор до последней правки расположения кнопки
  возврата **4 passed (87,66 с)**, /tmp/ritm-t39e2b-replay-ui.log.
  Проверяются старые стадии/поле/инвентарь, скрытые изменяющие действия,
  защита worker от прямого запроса изменения, replay старой покупки, звезда/
  лимит 20/удаление старого снимка, новый процесс, отключение и restore.
  Изменение только баланса не посылает gardenArchiveChanged (QSignalSpy).
- Хранение/транзакционный expected_month: **14 passed (1,07 с)**,
  /tmp/ritm-t39e2b-storage.log. Старый receipt проходит до проверки месяца;
  новая запись с целевым архивным месяцем отклоняется без изменения данных.
- Native xcb архивный набор: **4 passed (60,06 с)**, из них один чистый тест
  метаданных и три GUI-случая; /tmp/ritm-t39e2b-native-final.log. После финального
  размещения возврата из выключенного сада: архив/view + worker/live
  **2 passed (46,18 с)**, /tmp/ritm-t39e2b-native-check.log.
- Расширенный `tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py
  tests/test_focus_stability.py`: **291 passed, 1 failed (335,11 с)**,
  /tmp/ritm-t39e2b-final-v3.log. Все новые случаи архива прошли. Старый
  test_month_rollover_worker_and_editor_gui отказал на точном сравнении
  controller.error после ручной отправки устаревшей команды. Его отдельный
  повтор до изменения сценария: **1 passed (15,76 с)**,
  /tmp/ritm-t39e2b-month-repro.log. В БД отказавшего теста проверены: 1 предмет
  ноября, пустой травяной декабрь и кошелёк 20, несохранённых изменений нет.
- Добавлен idle после screenshot перед прямым _submit в сценарии ротации,
  диагностическое сообщение assert сохранено. Финальные повторы:
  **offscreen 1 passed (15,53 с)**, /tmp/ritm-t39e2b-month-final.log;
  **native xcb 1 passed (12,69 с)**, /tmp/ritm-t39e2b-month-native.log.
  Все 292 случая проверены по совокупности. Точная причина единичного
  отказа сравнения ошибки не установлена, стабильность на основании
  повторов не объявляется; runtime ради этого отказа не менялся.

Первый сценарий выбора 20-го месяца отправлял стрелки в закрытый ComboBox,
создавая несколько асинхронных запросов. Исправлен ввод: открытие списка,
End/Enter и ожидание публикации выбранного месяца; отдельный native-limit
1 passed (6,82 с), затем прошли окончательные наборы выше. По визуальному
осмотру панель 640×480/150% сокращена до компактных списков раздела/месяца и
звезды; масштаб/осмотр предметов доступны. Возврат из выключенного/пустого
сада остаётся доступен. Два прерванных расширенных прогона во время доводки
не считаются завершёнными проверками.

Ruff check/format --check: 216 файлов passed; qmllint всех QML без
предупреждений (/tmp/ritm-t39e2b-qmllint.log пуст), diff passed. Осмотрены
native wide/narrow, синтетические PNG — artifacts/garden-archive-t39e2b/.
Внешние сервисы/аккаунты и личный профиль не использовались. Схемы v13/v7
и зависимости прежние. Windows/Wayland, сборка и весь pytest проекта
не проверялись в этом шаге. Экспорт — отдельный T39e3.

## T39e2a — автоматическая ротация, 25 ноября

- Расширенный набор `tests/test_garden*.py tests/test_profile_backup.py
  tests/test_backup.py tests/test_focus_stability.py`: **287 passed (238,43 с)**,
  /tmp/ritm-t39e2a-final.log. Включены миграции/парные restore, worker/recovery,
  редактор/прогресс и три сценария стабильности фоновых операций D05.
- Новый tests/test_garden_month.py: **7 passed (14,72 с)**,
  /tmp/ritm-t39e2a-month.log. Шесть сценариев application проверяют локальную
  полночь с фокусом/валютой/имуществом, доставку старой очереди, выключенный
  период, большой пропуск/избранное/возврат часов, старт с неподтверждённой
  сессией и повторную ротацию после restore старой копии.
- Новый GUI-сценарий проверяет idle timer 60 секунд, смену участка без фокуса,
  сброс выбора/размещения, отклонение старой команды, переход таймера к 5
  секундам и отсутствие выплат за выключенный период. Offscreen входит в
  семь случаев выше; **native xcb 1 passed (10,40 с)**,
  /tmp/ritm-t39e2a-native.log. Окно осмотрено, снимок сохранён в
  artifacts/garden-month-t39e2a/linux-new-month.png.
- Прежние pure runtime: **12 passed, 6 deselected (1,37 с)**,
  /tmp/ritm-t39e2a-runtime.log. Ожидание «старый участок после следующего месяца»
  заменено на проверку новой принятой ротации.

Первый вариант новой заготовки ожидал деление месячного достижения по
интервалам ноября/декабря. Проверка контракта GARDEN_ACHIEVEMENTS.md показала,
что часы относятся к местному месяцу события оплаты. Исправлено ожидание;
правила начислений/месячных целей не менялись.

Ruff check/format --check: 213 файлов passed; qmllint всех QML — без
предупреждений (/tmp/ritm-t39e2a-qmllint.log пуст), diff passed. Схемы v13/v7
и зависимости не менялись. Личный профиль/аккаунты/внешние сервисы не
использовались. Windows/Wayland, сборка и полный pytest проекта отдельно
не запускались. Просмотр архивного поля и кнопки избранного ещё T39e2b.

## T39e1b — хранение архива, 23 ноября

- Первый набор модели/хранилища/наград/событий/оплаты/парных копий:
  **209 passed (28,14 с)**, лог /tmp/ritm-t39e1b-core.log.
- Новые проверки хранения и профильных копий: **34 passed (19,41 с)**,
  /tmp/ritm-t39e1b-new.log. Затем добавлены ещё 3 проверки повреждённого
  архива; они входят в расширенный прогон ниже.
- `.venv/bin/pytest -q tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py`:
  **276 passed, 1 failed (195,31 с)**, /tmp/ritm-t39e1b-final.log. Отказ
  test_garden_progress_gui_and_reopen в режиме restore: после успешных
  проверок суммы/достижений не завершился storage idle при возврате к саду.
  Схемы/содержимое/миграции/backup, остальные сценарии worker/редактора passed.
- Отдельный повтор исходного GUI-теста: **1 passed (32,99 с)**,
  /tmp/ritm-t39e1b-progress.log. Причина единичного timeout не установлена;
  на основании одного повтора стабильность не объявляется.
- Финальный связанный набор progress GUI + worker restore/closing_restore:
  **3 passed (60,47 с)**, /tmp/ritm-t39e1b-restore-final.log. В совокупности
  все 277 случаев расширенного набора прошли; начальный единичный timeout
  не скрыт и его причина остаётся ограничением проверки.

13 новых случаев хранения проверяют автоматическое создание вложенной папки,
миграцию v6 без сброса и отказ open с новым месяцем, повторное открытие,
предел 20 избранных/пропущенные месяцы, истечение снимков без удаления
финансовых строк и квитанций, replay покупки, запрет продажи архивного
предмета, старые ревизии/поколения, повреждённые ссылки/лимит/срок хранения.
Сбои SQLite при смене месяца/отметки/удалении снимка откатывают всю операцию.
Первый вариант тестового сбоя ротации не сработал: выбранный избранный снимок
правомерно не удалялся. Точка сбоя перенесена на UPDATE текущего состояния;
ожидаемый rollback после этого проверен. Это исправление заготовки теста.

Два новых профильных случая проходят backup/preview/restore для старой v6 и
новой v7 с избранным садом вне обычного окна, валютой/ростом/достижениями/
историей оплаты; новое поколение блокирует старую команду ротации. Старые
тестовые схемы v1–v5 приведены к действительным таблицам до появления v7.
Ruff check/format --check всего проекта: passed (211 файлов); diff passed.
Внешние сервисы и личный профиль не использовались. Qt GUI — offscreen;
нативный осмотр, Windows, сборка и полный pytest проекта не повторялись.
Worker/UI новых операций ещё нет: отдельный выпуск T39e2.

## T39e1a — модель архива, 22 ноября

`.venv/bin/pytest -q tests/test_garden_archive.py tests/test_garden.py tests/test_garden_rewards.py tests/test_garden_achievements.py`
— **138 passed (4,45 с)**, из них 43 новых случая архива. Проверены неизменяемость
имущества/точный кошелёк, пустой новый месяц, повтор/возврат часов, годовые
границы/пропуски до 9999 года, окно 12 месяцев, 20 избранных включая текущий,
отказ без вытеснения, очистка после снятия отметки и 10-летняя последовательность.
Неканонические месяцы и повреждённые входные снимки отклоняются.

Ruff check и format --check всего проекта — passed (210 файлов), diff --check
— passed. Проверки не открывают личный профиль и не обращаются к внешним сервисам.
Полный pytest, GUI, сборка и Windows не повторялись: добавлен отдельный чистый
модуль, runtime/QML/хранение прежние. Сохранение архива/миграции и парный
backup/restore должны проверяться в T39e1b до подключения в приложении.

Это план проверок приложения. T01 добавляет тесты первоначального запуска, T02 — проверку самостоятельной Linux-поставки. Бизнес-сценарии ниже относятся к последующим задачам.

## Порядок работы

Для изменения правил — проверить соответствующие сценарии Python. Для хранения — добавить проверку с временной SQLite-базой и перезапуском. Для QML — запустить интерфейс и проверить отображение/ввод; автоматическая логика не заменяет осмотр окна. Для платформенных возможностей — указать реальную ОС и графическую сессию. Для упаковки — проверить готовый артефакт отдельно от исходников.

Команды после T01 должны быть описаны в DEVELOPMENT и реально выполнены. Повторять и расширять проверки при новых изменениях, ошибках или нерешённых рисках. Проверки документов не называть тестами приложения.

## DR18 — папоротник в углу «Джунглей»

- Windows, Qt offscreen. Сценарий оформления прошёл. Проверены загрузка папоротника, зазор до меню и скрытие в компактном режиме. Снимок работающего окна — `artifacts/jungle/corner-fern.png`. Пройдены qmllint, Ruff и git diff --check.

## DR17 — скольжение капель в «Джунглях»

- Windows, Qt offscreen. Сценарий оформления прошёл с увеличенной длительностью скольжения. Проверены смена точки и остановка капель при уменьшении анимаций. Ссылки на изображения листьев удалены. Пройдены qmllint, Ruff и git diff --check.

## DR16 — листья и скользящие капли

- Windows, Qt offscreen. Три теста оформления прошли. Проверены интервал в пять секунд, смена точки, движение капли вниз и остановка при снижении анимаций.
- В сценарии календаря проверены лист в правом углу карточки, листья над расписанием и капля поверх открытого диалога. В отдельном укороченном прогоне щелчок по обезьянке не сработал, хотя в полном сценарии он прошёл. Проверки qmllint, Ruff и git diff --check пройдены.

## DR15 — края панелей в «Джунглях»

- Windows, Qt offscreen. Три теста оформления и сценарий прокрутки календаря прошли. Проверены лягушка, насекомые и щелчок по обезьянке в расписании.
- На снимках задач и расписания проверено отсутствие лиан и папоротника поверх интерфейса и вокруг панелей. Пройдены qmllint и git diff --check.

## DR14 — лягушка и растения в «Джунглях»

- Windows, Qt offscreen — 3 теста оформления и 1 сценарий прокрутки календаря прошли. Проверены зазор до силуэта для двух насекомых при захвате и для пролёта мимо, видимость стебля, остановка анимации и компактная раскладка.
- На снимках задачи и расписания осмотрены стебель, изгиб языка, лианы и увеличенный папоротник. Снимки — `artifacts/jungle/catch.png` и `artifacts/jungle/planning.png`. Пройдены qmllint, Ruff и git diff --check.

## DR13 — просмотр «Джунглей»

- Windows, Qt offscreen — 30 passed. Сценарий выбрал «Джунгли» через «Вид» при выключенном саде, проверил запись темы в профиль и отсутствие достижения и базы сада. Тесты достижений подтвердили прежние условия их начисления.
- Готовое окружение Linux WSL из D12 отсутствовало, прогон D13 выполнялся в Windows. Пройдены qmllint, Ruff и git diff --check.

## DR12 — «Лес после ливня»

- Windows, Qt offscreen. Набор оформления — 3 passed. Проверены переключение темы, чередование стрекозы и бабочки, движение языка при захвате, отключение пролётов, компактная раскладка при 150% и границы текстуры деревянной кнопки.
- Windows, сценарий прокрутки календаря — 1 passed. Проверены поля и полоса прокрутки «Джунглей» при 100%, щелчок по обезьянке, её скрытие и возвращение. Сценарии трёх других тем прошли в том же прогоне.
- Linux через WSL, Qt offscreen, зафиксированное окружение проекта. Набор оформления и планирования — 29 passed.
- Осмотрены снимки задач, расписания и компактного окна из временного профиля в `artifacts/jungle/`. Нативный рабочий стол и установщики в проверку не входили. Проверки qmllint, Ruff и git diff --check пройдены.

## DR11 — пролёты в «Обсерватории»

- Windows и Linux WSL, Qt offscreen. В каждой среде прошли три теста оформления, включая сценарий смены темы и перезапуска. Сценарий проверяет правый и левый метеоры по очереди, пролёт НЛО после пары метеоров, загрузку текстуры, направление движения, уменьшение НЛО и остановку пролётов при уменьшении анимаций.
- На снимках рабочего QML проверены видимость НЛО на фоне туманности и след левого метеора за заголовком. Снимки — `artifacts/observatory/saucer.png` и `artifacts/observatory/left-meteor.png`.
- Пройдены qmllint, Ruff и git diff --check.

## DR09 — космическая тема «Обсерватория»

- Windows, Qt Quick offscreen с программным рендерингом, итоговый прогон — 5 passed. В промежуточном прогоне проверка возврата «Мяты» в «Графит» один раз завершилась ошибкой; в итоговом прогоне она прошла. Сценарии оформления проверяют выбор через «Вид», перезапуск с сохранённой темой и масштабом, реакцию на курсор, появление НЛО и метеора и остановку анимаций. Сценарий календаря проверяет зазор до полей расписания, сетки и шкалы дня при 100%, 125% и 150% в трёх темах и щелчок по выглядывающему персонажу с последующим возвращением.
- Ubuntu в WSL, Qt offscreen. Набор из test_appearance.py, test_planning.py и test_garden_achievements.py — 58 passed. Контрольные прогоны переключения темы с анимациями и календаря с персонажем прошли на итоговых файлах.
- Визуально осмотрены снимки задач и окна расписания из временного профиля. Копии — `artifacts/observatory/tasks.png` и `artifacts/observatory/planning.png`. Нативный рабочий стол и установщики в эту проверку не входили.
- Проверки qmllint, Ruff и git diff --check пройдены.

## D02 — тёмная тема «Графит»

- Ubuntu 26.04 в WSL, Qt offscreen. Итоговый набор задач, навигации, календаря, статистики, Pomodoro, материалов и оформления — 84 passed. Дополнительный прогон с садом дал 105 passed и один сбой в сценарии оформления: кнопка создания задачи была недоступна во время фоновой загрузки сада после лишнего перехода. Переход исключён из сценария оформления, отдельный повтор — 3 passed. Наборы пересекаются.
- Windows offscreen, Python 3.12 и PySide6 6.12.0. Итоговый прогон `tests/test_appearance.py tests/test_weekly_statistics.py` — 7 passed. Проверены четыре темы, системный режим, фокус, клавиши, возврат к списку, масштабы и перезапуск. Расширенный прогон Windows выявил отдельные проблемы сохранения настройки паузы фокуса, регистрации, резервного копирования и сценариев сада.
- Визуально осмотрены четыре работающие вкладки при 1120×780 и 640×480/150%, состояние формы создания и сообщение о пустом названии. Снимки с демонстрационными данными — `artifacts/graphite/`. Нативный показ окон и сборка установщика не входили в этот прогон.
- `qmllint` всех QML, Ruff check/format и `git diff --check` пройдены.

## D03 — доводка «Графита»

- Windows Qt offscreen, `tests/test_appearance.py tests/test_weekly_statistics.py` — 8 passed. Новый сценарий проверяет центр и скругление диалогов, видимость и расстояние между кнопками и рамкой, скругление флажков и числового поля, кнопку удаления и применение «Графита» к саду при 1120×780/100%, 900×650/125% и 640×480/150%.
- Ubuntu 26.04 WSL, Qt offscreen. Расширенный набор — 163 passed, 1 skipped. Повтор после унификации полей и прокрутки, включая сад, помощника и Pomodoro — 100 passed, 1 skipped. После уточнения правого поля прокрутки и интервала карточки задачи повторно пройдены геометрия темы, черновики помощника и сценарий задач — 3 passed. Наборы пересекаются. Пропущена проверка Desktop Entry, которой нужны инструменты GLib.
- В сценарии сада проверены включение, покупка, размещение, удобрение, отмена и подтверждение продажи, масштаб поля, компактная панель и восстановление. Настройки, компаньон, помощник, сад и карточка задачи визуально осмотрены по снимкам в `artifacts/graphite-polish/`. Все снимки используют временные профили. Нативные окна и установщик в этот прогон не входили.
- Пройдены `qmllint`, Ruff check/format и `git diff --check`. Запуск приложения из исходников проверен в Windows offscreen.

## D04 — геометрия «Графита»

- Windows Qt offscreen, `tests/test_appearance.py tests/test_task_navigation.py` — 20 passed. Проверены помощник справа от навигации и перемещение при её скрытии, граница и выделение открытого меню, выбор мышью и клавиатурой, отмена по Escape и зазор между полосой прокрутки и кнопками.
- Ubuntu 26.04 WSL, Qt offscreen — 98 passed. Прогон включал оформление, задачи, навигацию, календарь, события, помощника, навыки и сценарий редактирования сада.
- Осмотрены снимки из временного профиля при 1120×780/100%, 1300×820/125% и 640×480/150%. Снимки — `artifacts/graphite-detail-layout/`. Пройдены `qmllint`, Ruff check/format, Windows smoke-test из исходников и `git diff --check`. Нативный показ окон и установщик отдельно не проверялись.

## DR05 — макеты светлой темы

- Windows Qt offscreen, 1160×740. Визуально осмотрены задачи и форма «Новая задача» во всех трёх вариантах. Экспорт проверил клик по кнопке, фокус на названии, положение формы справа от навигации, Escape и открытие с уменьшенным движением. Пройдены qmllint, Ruff и проверка пробелов Git.
- Для основных сочетаний текста и фона минимальный расчётный контраст — 4,80:1, для границ полей и вторичных кнопок на основных поверхностях — 3,34:1. Повторный экспорт тёмных макетов побайтово совпал с сохранёнными PNG.

## DR06 — «Мята» в приложении

- Windows Qt offscreen, `python -m pytest tests/test_appearance.py tests/test_task_navigation.py tests/test_weekly_statistics.py -q` — 24 passed. Использовано проектное окружение Windows с `tzdata` и системными шрифтами для проверки QML.
- Ubuntu 26.04 WSL, Qt offscreen с зафиксированными зависимостями — 109 passed. Прогон охватил оформление, задачи, навигацию, календарь, события, статистику, помощника, навыки и редактирование сада с ресурсами проекта.
- Сценарий переключал «Графит» и «Мяту» в открытом интерфейсе и сравнивал координаты, размеры и видимость элементов. Проверены 1120×780 при 100%, 1300×820 при 125% и 640×480 при 150%. Сравнивались навигация, элементы задач, календаря, статистики, материалов, сада, окна приложения и компаньона, рамка открытого списка и кнопки формы задачи. Проверены центр «Помощника» справа от навигации, отступы, скругление флажков и зазор между полосой прокрутки и кнопками.
- Осмотрены снимки рабочего QML из временных профилей в `artifacts/mint/` (Ubuntu WSL) и `artifacts/mint/windows/`. Осмотр включал открытый список, настройки, полосу прокрутки, форму в компактном окне и работающий сад. Проверки отображения выполнены в Qt offscreen. Нативный показ окон и установщики требуют отдельной проверки.
- Пройдены qmllint всех QML-компонентов приложения, Ruff для изменённых сценариев, Windows smoke-test из исходников и `git diff --check`.

## DR07 — прокрутка календаря

- Проверен зазор между полосой прокрутки и крайней колонкой «Недели» и «Месяца», шкалой дня, полями рабочих часов, выбором задачи и полем конца периода. В компактном окне проверены также поля начала и конца в редакторе записи. Обе темы проверены при 1480×930 и 100%, 1300×820 и 125%, 640×480 и 150%. Сценарий проверяет прокрутку месяца и выбор дня у правой границы.
- Ubuntu 26.04 WSL, Qt offscreen — 47 passed. Прогон использовал `tests/test_calendar_ui.py tests/test_calendar_events.py tests/test_calendar_drag.py tests/test_planning.py`. Пройдены qmllint, Ruff, Windows smoke-test и проверка пробелов Git. Снимки рабочего QML в Windows Qt offscreen из временного профиля — `artifacts/calendar-scroll/`. Нативная графическая сессия требует отдельной проверки.
- Windows Qt offscreen, тот же набор — 45 passed, 2 failed. Проверка прокрутки прошла. Сбои `test_hours_atomic_restart_validation_and_failure` и `test_planning_gui_and_restart[restart]` связаны с заменой открытого временного файла рабочих часов (`WinError 32`). Воспроизведены в отдельной копии исходного `cc8dabb`.

## DR08 — положение «Помощника»

- Windows Qt offscreen, `tests/test_appearance.py -k dialog-and-garden-layout` — 1 passed. Сравнены положение и размеры при смене темы на масштабах 100%, 125% и 150%. При ширине 1040 проверен зазор до видимой панели, при ширине 1000 проверено центрирование в окне со скрытой панелью.
- Ubuntu 26.04 WSL, Qt offscreen, `tests/test_appearance.py tests/test_assistant_drafts.py` — 32 passed. Осмотрены снимки рабочего QML в обеих темах из `artifacts/assistant-position/`. Пройдены qmllint, Ruff, Windows smoke-test и проверка пробелов Git.

## Дерево, выполнение и веса — S02–S03

- Создание задачи только с названием; отсутствие времени/сложности отличается от нулевого значения.
- Валидация сложности 1–10 и ограничение двумя уровнями подзадач.
- Задача без детей: 0% → 100% → 0% при отметке и снятии.
- Первый уровень без детей завершается вручную.
- Ветка 40% с тремя нижними пунктами: 0/3, 1/3, 2/3 дают 0%; 3/3 дают 40% главной задачи.
- Завершение главной задачи отмечает всех потомков; снятие отметки снимает все вложенные.
- Снятие одного нижнего пункта открывает предков и сохраняет завершённых соседей.
- Добавление невыполненного потомка открывает завершённого родителя.
- Равные веса для 1, 2, 3 и многих подзадач; сумма после округления и сохранения — 100%.
- Ручные веса 20/30/50; отклонение суммы; добавление/удаление с сохранением пропорций.
- Граничные случаи выбранной политики нулевого веса; удаление последней подзадачи; отсутствие деления на ноль.
- Одна транзакция на каскадное изменение; сохранение и повторное чтение результата.

## Список, сроки и календарь — S04–S05

- Задача без дедлайна, будущая, завершённая и просроченная попадают в правильные представления.
- Граница точного дедлайна проверяется управляемыми часами; сортировка устойчива при равных сроках.
- Категория, поиск, фильтры, раскрытие дерева и узкая карточка работают вместе.
- Дедлайн создаёт отметку, рабочие блоки создаются отдельно.
- Несколько блоков одной задачи, корректные начала/окончания, перенос мышью, изменение длительности и сохранение после перезапуска.
- Пересечение разрешено с предупреждением. Перенос дедлайна сохраняет блоки и обновляет предупреждения.
- Граница месяца, недели, года, локального дня и смена времени не теряют и не дублируют интервалы.

## Фокусировка и статистика — S06–S07

- Секундомер, плановая длительность, достижение её конца и продолжение.
- Пауза исключена из фактического времени; многократная пауза не создаёт двойной учёт.
- Одновременно одна сессия, в том числе после повторного нажатия и перезапуска.
- Ручная запись и исправление; отклонение отрицательных/некорректных интервалов.
- При включённой автопаузе сон и блокировка приостанавливают сессию; продолжение вручную. При выключенной — фактически прошедшее время учитывается; ручная пауза сохраняется. Физический сон на реальном стенде отмечать отдельно.
- Сбой/принудительное завершение приводит к предложению проверить незавершённую сессию.
- Сессия через полночь распределяется по дням; изменение системных часов не создаёт отрицательной длительности.
- Недельный расчёт: 100/50/0 → 50%; без срока и прошлые дедлайны исключены; пустая неделя имеет пояснение.
- Изменение дедлайна/состава пересчитывает полосу и число задач; время не начисляет прогресс.

## Файлы, корзина, копии — S08–S09

- Копирование вложения у каждого уровня; перенос/удаление оригинала не нарушает копию.
- Одинаковые имена файлов не перезаписывают разные вложения.
- Ошибка доступа/нехватка места не оставляет фиктивное успешное вложение.
- Корзина восстанавливает дерево, веса, связанные записи и вложения согласованно; оригиналы сохраняются при очистке.
- Ручная копия содержит данные и вложения; автоматическая выполняется раз в локальный день при запуске.
- Ротация оставляет семь автоматических копий и сохраняет ручные.
- Восстановление проверяется через фактическое чтение задач и открытие файлов.
- Повреждённая копия, отсутствующее вложение, прерванное восстановление сохраняют работоспособный предыдущий профиль.
- Работающая SQLite с WAL копируется согласованно; ключи отсутствуют в архиве.

## Помощник и навыки — S10–S11

- Подменный провайдер возвращает корректный, пустой, повреждённый и недопустимый ответ; приложение проверяет глубину дерева, веса, время и целевые ID.
- До подтверждения данные неизменны; черновик редактируется; отмена сохраняет предыдущие данные.
- Двойное подтверждение, повтор после ошибки, поздний ответ отменённого запроса не создают дубликаты.
- Изменение задачи после получения черновика обнаруживается перед применением.
- Передаётся только выбранный контекст; остальные задачи и вложения автоматически не попадают в запрос.
- TXT/MD/текстовый PDF извлекаются; скан/ошибка файла дают понятное сообщение; внешнее содержимое не предоставляет новых полномочий.
- План учитывает доступные часы, занятость, дедлайн и недостаток времени; запись блоков после подтверждения.
- Отсутствие ключа, недоступность API, отмена и медленная сеть сохраняют доступность UI и офлайн-функций.
- Ключи исключены из логов/истории/копий; недоступное системное хранилище переводит ключ в режим только в памяти.
- История удаляется и отключается; текстовый навык сохраняет обычные ограничения помощника.
- Живая платная проверка требует отдельного согласования и отмечается отдельно от подменных тестов.

## Интерфейс и платформа — S12–S13

- Светлая/тёмная/системная темы, клавиатурный фокус, масштабирование, русские тексты и подписи статусов.
- Компаньон: прозрачность, клики через фон, перетаскивание, сохранение положения/размера, восстановление при изменившемся экране.
- Четыре состояния и реплики работают без сети; настройки частоты/перерыва/уменьшения анимаций применяются.
- Временное скрытие, полное отключение, полноэкранная работа и управление фокусировкой из меню.
- Крестик оставляет программу доступной через трей; «Выйти» корректно завершает сессию и процесс.
- Отсутствие трея не оставляет скрытый недоступный процесс.
- Автозапуск по умолчанию выключен; изменение и отмена настройки проверены в пользовательской сессии.

## Готовый артефакт

Проверить на чистой поддерживаемой системе без Python, PySide6, uv и исходников проекта. Зафиксировать ОС, архитектуру, графическую сессию, формат артефакта и необходимые системные библиотеки.

Проверить запуск из другого каталога, пути с пробелами/кириллицей, QML/изображения/Qt-плагины, создание профиля, обновление программы с сохранением профиля, офлайн-режим, корзину и восстановление копии. Убедиться, что пользовательские данные и секреты отсутствуют в поставке.

Офскрин-проверка QML полезна как предварительная диагностика. Она не подтверждает прозрачность окон, трей, перетаскивание, сон и поведение на рабочем столе. Windows и Wayland получают отдельные записи результатов.

## Демонстрационный сценарий перед сдачей

1. Создать лабораторную со сложностью, ожидаемым временем и точным сроком.
2. Создать два уровня подзадач, изменить веса, проверить частичное и каскадное завершение.
3. Найти задачу через список, категорию и фильтры; показать выделенную просроченную задачу.
4. Создать несколько блоков в календаре, перенести один, показать предупреждение о пересечении.
5. Записать фокус-сессию с паузой, проверить фактическое время и недельный прогресс.
6. Прикрепить файл, перезапустить приложение и проверить сохранение.
7. Показать черновик ИИ через подменный провайдер либо отдельно согласованное реальное подключение; отредактировать и подтвердить однократно.
8. Показать компаньона и отключить его.
9. Удалить и восстановить задачу; создать и восстановить резервную копию в тестовом профиле.
10. Повторить основной запуск из готовой поставки.

## Отчёт о проверке

### T20 — 12 ноября 2026 года

185 тестов, Ruff и qmllint пяти QML прошли. Новые проверки охватывают четыре ключа тем и системный режим, сохранение масштаба, отказ атомарной записи, перезапуск и клавиатуру. Проверены блокировка сочетаний при открытой форме, Tab, применение 150% в 640×480 и возврат масштаба с клавиатуры. Сценарий X11 пройден, кадры базовых палитр, пустых разделов и узкого диалога осмотрены.

После уточнения размеров повторены тесты оформления и календарных жестов. Все профили временные. Полный художественный дизайн тем отложен по просьбе пользователя.

### T19 — 10 ноября 2026 года

182 теста, Ruff и qmllint прошли. Проверены снимок при WAL, восстановление задачи и корзины, вложения и ссылка на общий материал, исключение файла ключа, ротация и сохранность ручных копий. Проверены повреждённый файл, смена архива после проверки и отказ переключения базы без потери прежних данных.

В X11 на временном профиле проверены создание архива, выбор ZIP, дата, отмена и подтверждение восстановления. Кадр осмотрен. Windows, Wayland и самостоятельная поставка не проверялись.

### T18 — 10 ноября 2026 года

178 тестов, Ruff и qmllint прошли. Проверены восстановление набора связанных данных после повторного открытия, очистка только выбранной записи, сохранность оригинала, общих материалов и независимых событий, блокировка очистки при незавершённой сессии и защита отдельно архивированных потомков. Искусственный сбой SQLite откатывает изменения, отказ удаления копии сохраняет очередь для повтора.

В X11 проверены выбор, отмена, подтверждение и восстановление оставшейся записи на временном профиле.

### T17a — 10 ноября 2026 года

173 теста, Ruff и qmllint прошли. Проверены миграция v7 с существующим вложением, загрузка материала без владельца, связи с несколькими владельцами, повторное прикрепление, отсутствие дополнительной копии, открытие после перемещения оригинала и возврат ссылки из корзины после перезапуска.

В X11 проверены вкладка, файловый диалог, выбор материала из вложений и передача одного сохранённого файла обработчику из обеих точек. Использованы временные профили.

### T17 — 10 ноября 2026 года

172 теста, Ruff и qmllint прошли. Проверены миграция v6, копирование на трёх уровнях, одинаковые имена, откат при неполном копировании и отказе SQLite, сохранность при переносе оригинала и восстановлении узла. В X11 проверены выбор файла, передача копии обработчику и сообщение об отсутствующей копии. Кадр осмотрен.

Временный внешний обработчик получил копию через резервный путь Qt на Linux. Изолированная проверка портала не прошла из-за ошибок запуска его служб. Windows, Wayland и самостоятельная поставка не проверялись. Личные профили не использовались.

### T16 — 9 ноября 2026 года

168 тестов, Ruff и qmllint прошли. Проверены среднее 50% для 100/50/0, исключение задач без дедлайна и за границей недели, даты завершения, пустая неделя, переходы через местную полночь и смену времени, миграция v5 и сохранение даты после восстановления задачи из корзины.

Сценарий X11 с временным профилем проверяет вкладку статистики, перенос срока, недельную навигацию, изменение прогресса после завершения и обновление просроченных по часам. Кадр осмотрен. Offline-сборку wheel остановило отсутствие Hatchling в кеше.

### T15 — 9 ноября 2026 года

164 теста, Ruff и qmllint прошли. Сценарий в X11 на отдельной шине D-Bus проверяет получение сигналов, очередь при занятой базе, учёт времени до сигнала, отсутствие автоматического возобновления, отмену выхода и закрытие только после сохранения. В среде, где запрещено создавать сокет D-Bus, полный набор вызывает те же обработчики напрямую. Отдельная проверка с настоящим logind подтвердила получение и освобождение delay inhibitor.

Физический сон и блокировка рабочего стола не запускались. Windows, Wayland и другие рабочие столы не проверялись. Все записи сделаны во временных профилях.

### T14 — 9 ноября 2026 года

163 теста прошли, включая четыре новых проверки. Принудительно завершённый процесс оставляет сессию в базе. Новый процесс ждёт подтверждения, отклоняет неверное окончание и сохраняет подтверждённое. Также проверены резервный вариант по последней отметке, правка с проверкой ревизии, исключение пауз, распределение по полуночи и по 23-часовым суткам. После повторного открытия итог и история сохраняются.

Сценарий восстановления, ручной записи и редактирования прошёл offscreen и в X11 с временным профилем. Кадры диалога и истории осмотрены. Ruff и qmllint прошли.

### T13 — 9 ноября 2026 года

159 pytest passed. Три новых теста проверяют исключение пауз, достижение плана и работу сверх него, историю после перезапуска и корзины, отказ от устаревшей команды, откат при сбое замены сессии и отсутствие отрицательной длительности. GUI-сценарий пройден offscreen и в X11. Проверены запуск из карточки, управление из календаря, подтверждение замены, секундомер, история и отсутствие начисления прогресса. Кадры таймера и истории осмотрены.

Ruff и qmllint прошли. Использованы временные профили. Offline-сборка wheel остановилась на отсутствующем в кеше Hatchling. Standalone, Windows и Wayland не проверялись.

### T12a — 8 ноября 2026 года

156 pytest passed, Ruff check/format, qmllint трёх QML — успешно. Восемь тестов test_calendar_events.py проверяют обязательное название без фиктивной задачи, общие пересечения и независимое время задач, переименование/перенос/конфликт изменений, календарную проекцию, миграцию v3 с живыми и архивными блоками, полный откат после замены таблицы при искусственной ошибке, SQL-ограничения и GUI с повторным процессом. Прежние тесты миграций v1/v2 также проходят до текущей v4.

Native GUI xcb/Cinnamon — 1 passed: создание в пустом профиле, ошибка пустого названия, пересечение с задачей, переименование, перенос между днями и по шкале, растягивание, сохранность после удаления задачи и перезапуска. Проверены неделя/месяц и узкая форма; кадры осмотрены, artifacts/t12a/. Wheel собран offline, три QML включены; извлечённый пакет запущен из другой папки --smoke-test, код 0 без ошибок Qt. Личные данные не использовались; standalone T02, Windows/Wayland не перепроверялись.

### T12 — 8 ноября 2026 года

148 pytest passed, Ruff check/format, qmllint Main.qml/CalendarPane.qml/DayTimeline.qml — успешно. tests/test_calendar_drag.py добавляет 9 проверок: UTC-сдвиг и положительный размер, локальный перенос с точностью и DST, несуществующий/повторяющийся час, шкала 25 часов и подписи смещения, разрешения ночных ручек, сохранение неизменённой точности формы, запрет устаревшего expected, перенос продолжения ночного блока и полный GUI-сценарий.

ui_drag_scenario.py через Qt mouse press/move/release проверяет перенос в другой день с конфликтом, сдвиг на 30 мин, растягивание на 15 мин с выходом за срок, Escape, искусственную ошибку SQLite и сброс previewDelta к 0 при прежней записи, точную форму, внешнее изменение и отказ устаревшей команды. Новый процесс восстанавливает тот же блок и сумму. Главная задача и дедлайн не меняются. preventStealing добавлен после воспроизведённого перехвата жеста Flickable; финальный сценарий проходит.

Native-команда `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_calendar_drag.py::test_pointer_gui_changes_and_failure_rollback -q --tb=short --basetemp=/tmp/ritm-t12-verified` — 1 passed на Cinnamon/X11, software renderer. Кадры шкалы/ошибки осмотрены и сохранены локально artifacts/t12/. Это программные жесты и осмотр изображений, не приёмка пользователем.

Wheel собран offline; Main.qml, CalendarPane.qml, DayTimeline.qml включены. Извлечённый пакет импортирован из временной папки и запущен оттуда --smoke-test, код 0, ошибок загрузки/типов нет. Standalone остаётся T02. Схема v3, все профили временные; личные данные не использовались, Windows/Wayland не проверены.

### T11 — 8 ноября 2026 года

Полный pytest — 139 passed. Ruff check/format и qmllint для Main.qml + CalendarPane.qml — успешно. tests/test_calendar_ui.py: 5 новых проверок периодов недели/месяца через год, високосного февраля, локального DST-ввода, дневных частей блока, отдельных дедлайнов и полного QML-сценария с ещё одним процессом.

GUI-сценарий проходит навигацию и «Сегодня», выбор дня и начальную дату формы, ошибку без очистки, отмену, создание двух пересекающихся блоков через полночь и срок, сумму 3 ч при ожидаемых 5 ч, переход из события к задаче, месяц/узкое окно, корзину/восстановление, обновление текущего дня после полуночи и новый процесс. Не создаётся блок только из-за назначения дедлайна. Прежние сценарии задач/корзины также проходят.

На настоящем Cinnamon/X11 выполнен `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_calendar_ui.py::test_calendar_qml_and_restart -q --tb=short --basetemp=/tmp/ritm-t11-verified`: 1 passed. Осмотрены неделя, месяц, узкий вид и форма с ошибкой; кадры скопированы в локальную artifacts/t11/. Это Qt-клики и осмотр кадров, не приёмка пользователем. Все профили временные.

`uv build --wheel --offline`: успешно; проверено содержимое обоих QML и новых Python-модулей. Wheel извлечён во временный каталог, запуск --smoke-test выполнен с проверкой фактического импорта оттуда и другой рабочей папкой; код 0, ошибок загрузки/типов нет. Существующие Qt-зависимости окружения используются, standalone не проверяется этим шагом. Самостоятельная поставка остаётся T02. Windows/Wayland не проверены.

### T10 — 8 ноября 2026 года

`uv run --locked pytest -q`: 134 passed; `ruff check .` и `ruff format --check .` — успешно. tests/test_calendar_blocks.py добавляет 22 проверки модели, хранилища и сценариев.

Проверены UUID/aware-даты/положительные интервалы, неизменяемость и сохранение ID, нормализация UTC, одинаковые местные часы при осеннем переводе и час фактической длительности при весеннем, отклонение несуществующего местного времени. Полуоткрытые соприкосновения не конфликтуют, частичные наложения складываются в сумму. Предупреждение о сроке учитывает окончание ровно в дедлайн и после него; отсутствие срока разрешено. Конфликты между разными задачами разрешены и возвращают ID соседнего блока.

Временная SQLite и отдельный новый процесс восстанавливают оба блока с прежними UUID и микросекундами. Создание для отсутствующей задачи/подзадачи и повторный ID отклоняются. Перенос/изменение длительности сохраняет ID и владельца; нельзя сменить владельца или изменить отсутствующий блок. Смена дедлайна сохраняет блоки и пересчитывает предупреждение, выполнение и ожидаемое время не меняются. Диапазонные запросы пересекают границу года, корректны в разных смещениях и на точных краях.

Удаление подзадачи сохраняет блоки главной задачи; удаление корня скрывает их и запрещает редактирование, физические записи остаются в базе. После открытия базы и восстановления корня интервалы возвращаются. Повторное создание владельца с ID архивной задачи запрещено. Миграция v2 с живой задачей/корзиной сохраняет обе и создаёт реестр; ошибка миграции не меняет исходные байты. SQL-ограничения защищают длительность/FK; ошибка записи откатывает изменение. Существующие тесты v1-миграции, дерева, корзины и QML тоже прошли.

UI не менялся, реальная графическая проверка и standalone-сборка на T10 не повторялись. Все профили временные; личные данные не открывались. Календарный интерфейс — T11, перенос мышью — T12. Windows и Wayland остаются непроверенными.

### T09 и удаление — 8 ноября 2026 года

Полный pytest — 112 passed; Ruff check/format и qmllint — успешно. tests/test_task_navigation.py добавляет 16 проверок: UTC/разные смещения и равенство дедлайна, совместные поиск/категории/состояния; миграция v1→v2 и сохранение байтов при её ошибке; удаление/восстановление главной задачи, первого и обоих состояний второго уровня после закрытия соединения; зависимость родитель/потомок; сохранение изменений после удаления; отказ на конфликт UUID без потери корзины/другой задачи; откат дерева и записи корзины при ошибке SQLite; атомарная запись категории; инициализация старых None-весов при восстановлении; сохранение выбранного ID при совпадающих названиях категорий.

ui_navigation_scenario.py через реальные Qt mouse/key events проверяет все группы, автоматический переход срока по управляемым часам, поиск нижнего пункта, фильтры, возврат выполненной задачи в работу, создание новой категории в форме, раскрытие дерева, широкую/узкую карточку и возврат к списку. Затем отменяет удаление, удаляет и восстанавливает оба уровня, проверяет пересчёт весов, удаляет главную задачу и восстанавливает её в ещё одном новом процессе. Сохранены категория, структура и метаданные. Полный сценарий T08 также продолжает проходить; общий тестовый helper теперь прокручивает контрол в его реальный viewport перед кликом.

`RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_task_navigation.py::test_navigation_qml_scenario_and_trash_restart -q` прошёл на Linux Mint/Cinnamon/X11, Qt Quick software renderer. Осмотрены кадры широкого окна, узких списка/карточки и корзины; они локально в artifacts/t09. При native-проверке добавлено ожидание подтверждённого размера от оконного менеджера, поскольку resize асинхронен. Qt ошибки привязок/типов отсутствуют. Это программный GUI-сценарий и осмотр изображений, не приёмка пользователем.

Использованы только временные профили. Вложения, календарь, фокус-сессии и окончательная очистка ещё не реализованы: T18 будет расширять базовую корзину на них. Standalone T02 не пересобирался, Windows/Wayland не проверены.

### T08 — 8 ноября 2026 года

Полный `uv run --locked pytest -q`: 96 passed. `ruff check .`, `ruff format --check .`, `pyside6-qmllint src/ritm/qml/Main.qml` — без ошибок. T08 добавляет 15 проверок формы/GUI/выхода и одну числовую регрессию весов: очень малые экспоненты отклоняются до создания огромного Fraction.

`tests/ui_scenario.py` запускается отдельным процессом из `test_task_ui.py`. Поля заполняются программно, кнопки нажимаются реальными Qt mouse events. Сценарий: задача с описанием, сложностью 7, длительностью 90 мин и точным сроком; неверная сложность не записывается и не очищает форму; два уровня, переименование обеих веток с ошибкой пустого названия, веса 40/60 и отклонение суммы 80 без потери ввода; прогресс 40→100→60, сохранение выполненного соседа; изменение названия/удаление срока без потери дерева; Escape отменяет черновик. Затем ещё один новый процесс загружает ту же задачу с прежним ID/прогрессом.

При эксклюзивной блокировке SQLite Qt-таймер освобождает её и интерфейс продолжает обрабатывать события. Недоступная папка снимает busy и показывает ошибку. Отдельно проверены точные исходные микросекунды/смещение при изменении других полей, неверные даты/числа, запрет перезаписи существующего ID. Реальные дочерние процессы основного приложения завершаются с кодом 0 по SIGINT и SIGTERM.

`RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_task_ui.py::test_qml_task_scenario_and_restart -q` пройден на Linux Mint/Cinnamon/X11. Визуально осмотрены широкое окно 1120×780, узкое 640×480, формы и ошибки, включая узкую форму. По результату исправлены цвета ProgressBar и явный светлый фон диалогов при системной тёмной теме. Кадры — `artifacts/t08/` (локально, не Git). Это автоматический GUI-сценарий и осмотр изображений, не приёмка пользователем.

Личные данные не использовались, все профили временные. Standalone T02 не пересобирался; Windows и Wayland остаются непроверенными. Группы сроков, категории, фильтры и полная адаптация узкой карточки — T09.

### T07 — 8 ноября 2026 года

`tests/test_task_weights.py`: 28 проверок равных долей для 0/1/2/3/7/10001 подзадач; стабильного округления и суммы 100%; независимости от точности Decimal context; ручного набора 20/30/50 по ID, сброса к равным; отклонения неверной суммы, точности, типов, NaN/Infinity и неполного набора. Проверены новая доля, сохранение пропорций до округления, нулевой вес, нормализация нулевых оставшихся веток, удаление последней ветки и прогресс 0→40→100→60 при изменении нижних пунктов. Невыполненная ветка с нулевым весом сохраняет незавершённый статус даже при 100% прогресса.

TaskService проверен с временной SQLite: ручные веса, откат неверного набора, добавление/удаление, сброс и повторное открытие. Тест T06 добавления адаптирован к назначению весов. `uv run --locked pytest -q`: 80 passed; Ruff check и format --check — без ошибок. UI не изменялся; Windows, Wayland и обновлённая самостоятельная поставка на этом этапе не проверялись.

### T06 — 8 ноября 2026 года

`tests/test_task_completion.py`: каскады в обе стороны, последний пункт/ветка, сохранение соседей, ручная пустая задача, повторная команда, неизменность исходного дерева и метаданных; добавление первого/второго уровня к завершённым родителям, включая первый нижний пункт ручной ветки; неверный ID, повторяющийся UUID и не-bool. TaskService проверен с временной базой и повторным открытием; ошибка SQLite при вставке потомка после изменения корня откатывает всё дерево, следующая корректная команда после ошибки работает.

`uv run --locked pytest -q`: 52 passed; Ruff check и format --check — без ошибок. UI не менялся, реальная графическая проверка не повторялась. Windows, Wayland и обновлённая самостоятельная поставка не проверялись на этом этапе.

### T05 — 8 ноября 2026 года

`tests/test_sqlite_store.py`: временные базы, кириллический путь, повторное открытие и чтение из нового процесса; точность Decimal, микросекунд и дедлайна, порядок и UUID обоих уровней; обновление без дубликатов; откат всего дерева при коллизии; ссылка на категорию и переименование; отказ от чужой базы/версии без изменения её байтов; ограничения уровней; защита от переполнения длительности.

`uv run --locked pytest -q`: 35 passed на Linux Mint / Python 3.12.3. Ruff check и format --check пройдены. UI не изменялся и с базой пока не связан. Проверки используют временные профили; готовая поставка T02 не пересобиралась.

### Исправление закрытия и T04

`tests/test_companion_shutdown.py`: реальный дочерний процесс с Qt-циклом; открытие меню и выбор действия закрытия, SIGINT и SIGTERM. До исправления меню приводило к таймауту; после исправления все три проверки дают код 0. Повторены на настоящем xcb через `RITM_SHUTDOWN_PLATFORM=xcb uv run pytest tests/test_companion_shutdown.py -q`. Исходный `companion_probe.py --verify` также пройден.

`tests/test_task_model.py`: структура лабораторной, стабильность UUID при редактировании, отсутствие необязательных значений, неизменяемость, валидация данных, глубина и повторяющиеся ID в разных ветках. Полный pytest: 27 passed. Проверки домена не требуют Qt/SQLite; репозиторные тесты startup/shutdown используют Qt.

### T03 — 8 ноября 2026 года

`uv run --locked python scripts/companion_probe.py --verify` пройден в настоящей X11-сессии. Применён XTest с учётом масштаба экрана: клик по прозрачному углу попал в собственное нижнее окно; клик по персонажу после поднятия нижнего окна остался у персонажа; перенос изменил положение на 40×30. Alpha угла — 0, тела — 255. Собственное fullscreen-окно скрыло компаньона, выход из fullscreen вернул его. Окна закрыты, курсор восстановлен. Отчёт `artifacts/t03/verification.json` и картинка остаются локальными. Это технический эксперимент, не тест готового компаньона на всех платформах.

Записывать: задача/версия; команда или ручные шаги; результат; проверенный стенд; ограничения. Статус «не проверено» сохранять явно. Не подменять проверку реальной упаковки успешным запуском из окружения разработчика.

### T01 — 8 ноября 2026 года

- `uv run --locked pytest`: 2 passed. Консольная и модульная точки входа открывают QML и завершаются в режиме smoke-test из отдельной папки с кириллицей и пробелом; Qt offscreen, временные XDG-каталоги.
- `uv run --locked ruff check .`, `uv run --locked ruff format --check .`, `uv run --locked pyside6-qmllint src/ritm/qml/Main.qml`: без ошибок.
- Реальный Qt backend xcb, Cinnamon/X11: окно показано, кадры 1000×680 и 640×480 осмотрены, программный клик по собственной кнопке закрывает окно.
- `uv run --project <репозиторий> --locked ritm --smoke-test` из `/tmp`: код выхода 0 на реальном X11.
- `uv build --wheel`: успешно; QML обнаружен в архиве wheel.
- Тесты логики задач, база, самостоятельная поставка, Windows и Wayland пока не реализованы/не проверены.

### T02 — 8 ноября 2026 года

- `uv run --locked --group packaging python scripts/build_linux.py`: standalone-папка, tar.gz и SHA256 созданы на Python 3.12.3 / PySide6 6.12.0 / Nuitka 4.2.2 / GCC 13.
- `check_linux_build.py --relocation-only`: реальная копия поставки в кириллической папке с пробелом, одинаковый `--version` до/после и успешный `--smoke-test`. На Nuitka 4.1.1 эта же проверка падала с SIGABRT; 4.2.2 устраняет дефект загрузчика путей.
- `check_linux_build.py`: также проверен Ubuntu 24.04-контейнер с перечисленными Dockerfile runtime-библиотеками. Python-команда отсутствует, исходники и `.venv` не монтируются, сеть отключена, поставка read-only, пользователь непривилегированный. Код выхода 0.
- Финальный архив извлечён с безопасным фильтром tar; проверены Main.qml, встроенный libpython, отсутствие symlink за пределы поставки и совпадение SHA256. Извлечённая копия снова прошла relocation/container-проверку.
- Настоящий X11-запуск из кириллического пути извлечённого архива: успешно, автоматическое закрытие успешно.
- Исходники: 2 pytest-теста запуска, Ruff и qmllint проходят. Бизнес-функции, Windows и Wayland остаются непроверенными.
- В минимальном контейнере Qt сообщает о переключении locale C на C.UTF-8; это предупреждение не мешает загрузке окна. Настоящий графический backend контейнерная offscreen-проверка не заменяет.


### T21 — 13 ноября 2026 года

Полный `uv run --locked pytest -q`: 189 passed (92,99 с); Ruff check/format и qmllint пяти QML — без ошибок. Четыре проверки T21: изоляция автозапуска по профилю, выключенное начальное состояние, включение/отключение, сохранение старого файла при отказе атомарной записи; проверка Desktop Entry и его фактический запуск через GLib с пробелами, кириллицей, `$`, обратной кавычкой, кавычкой, обратным слешем и `%` в пути. Последняя выявила особенность предварительной проверки executable в GLib; команда использует `/usr/bin/env --`, аргументы не проходят через shell.

GUI-процессы проверяют доступный и отсутствующий трей, скрытый старт, открытие из меню, отсутствие записи при отмене, сохранение/отключение автозапуска, настройки на 640×480 при 150%, продолжающий работать фокус после скрытия, возврат окна при потере трея, отмену выхода и выход с сохранением сессии. Итоговый выход проверяется завершением Qt-цикла, а не только невидимостью окна.

`QT_QPA_PLATFORM=xcb QT_QUICK_BACKEND=software uv run --locked python tests/ui_desktop_scenario.py /tmp/ritm-t21-native-final native`: успешно на Cinnamon/X11 с реально доступным треем. Меню активировалось программно через QAction, потеря трея моделировалась подменой проверки доступности; панель пользователя не перезапускалась. Осмотрены system-settings.png и system-settings-narrow.png в этом временном профиле. Физический выход из сессии/повторный вход для автозапуска не выполнялся; Desktop Entry действительно запускался системным GLib. Личный автозапуск и профиль не изменялись. Windows, Wayland и standalone T21 не проверены; самостоятельная поставка остаётся T02.


### T22 — 13 ноября 2026 года

Полный pytest — 216 passed (101,35 с). После добавления ещё одного сценария отката весь `tests/test_assistant_drafts.py` — 28 passed (7,22 с). Ruff check/format и qmllint шести QML прошли. 21 набор некорректных ответов проверяет неизвестные/повторные поля, внешние ID, глубину, размер, времена, сложность, некорректные/неполные веса. Другие проверки охватывают стабильные UUID, редактирование, сохранение старых веток, повтор после перезапуска, конкурирующие подтверждения, отказ записи дерева/квитанции, устаревший снимок и отсутствие воскрешения после удаления. Миграция и восстановление архива v9, резервная копия квитанций v10 и откат ошибочной миграции проверены на временных профилях.

GUI: отсутствие записи до подтверждения, правка названия/сложности/времени/дедлайна/веток/весов, ошибка ввода с сохранением текста, отмена, генерация в фоне, старый ответ после нового, защита ручных изменений и повторное подтверждение. Запрос к подменному провайдеру содержит только выбранную задачу, а не весь профиль. Ошибка адаптера показывается без его исходного текста. Отдельный Qt-таймер подтверждает отзывчивость при задержке.

`RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_assistant_drafts.py::test_assistant_gui_and_cancelled_late_response -q --basetemp=/tmp/ritm-t22-native`: passed на Cinnamon/X11; снимки предпросмотра, правок и узкого окна 640×480 при 150% осмотрены. После дополнения проверки полей повторён финальный X11-сценарий в /tmp/ritm-t22-final-native. Это программная GUI-проверка, не приёмка пользователем. Реальных запросов, аккаунтов и платного API нет. Windows, Wayland и standalone не проверялись.


### T23 — 13 ноября 2026 года, подменные проверки

Полный pytest — 231 passed (109,46 с). Затем финальный набор T23 расширен до 18 случаев (выбор альтернативной модели только явно, регистрация после ошибки exchange, повторное согласие с прежними client/host ID). Проверены RS256 и отклонение чужой подписи/issuer/audience/nonce/истечения, PKCE, loopback с неверным state и повторными полями, отмена, обновление/удаление токенов, отказ Secret Service и режим памяти, запрет посторонних origin, завершённый SSE, обрыв/частичный ответ и лимит без платного fallback. Сохранённые токены не выдаются в состояние QML, регистрация не содержит code/verifier/credentials. Полный набор запускался с разрешением loopback; без него тесты настоящего callback получают PermissionError.

GUI-проверка `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_chatgpt.py::test_connection_gui_with_fake_account -q --basetemp=/tmp/ritm-t23-native` — passed на Cinnamon/X11. Fake OpenAI, тестовые RSA-ключи, keyring и browser callback; ни настоящего аккаунта, ни внешней модели нет. Пройдены вход, каталог/выбор, запрет пробы до галочки, проба, смена адаптера, черновик/подтверждение и выход. Осмотрены chatgpt-connected.png и chatgpt-narrow.png (640×480, 150%). Ruff check/format, qmllint семи QML прошли.

Это не живая проверка OpenAI. Она остаётся условием завершения T23 и выполняется пользователем по CHATGPT_CONNECTION.md. Реальный браузерный вход, Secret Service с пользовательскими токенами, Windows/Wayland и самостоятельная поставка не проверены.


### T23 — ошибка до открытия браузера, 13 ноября

Воспроизведение: регрессия `test_connection_error_reports_safe_stage_and_network_cause` до изменения failed: DNS-ошибка без этапа превращалась в общий текст «Нет связи». После изменения Transport/ChatGPTError эта и пять проверок TLS/сертификата/таймаута/HTTP проходят. Сырые сообщения с тестовыми private/secret значениями не выходят в UI. Полный профильный набор `pytest tests/test_chatgpt.py tests/test_assistant_drafts.py -q` — 52 passed (14,68 с), с разрешёнными loopback-сокетами.

X11-сценарий подключения повторён в /tmp/ritm-t23-network-native: ошибка TLS до браузера сохраняет понятный этап, аккаунт не подключается, повтор на исправной подмене проходит. Снимок chatgpt-network-error.png; остальные действия подключения/черновика продолжают проходить. Ruff check/format и diff --check пройдены. Проверки проводились на временных профилях, реальные токены не использовались.

Отдельный публичный GET discovery без аккаунта из обычной сети дал SSLEOFError / UNEXPECTED_EOF_WHILE_READING до HTTP. Это подтверждённый внешний сетевой отказ, не успех авторизации. Пользователь сообщил отказ того же адреса в браузере. Системные сетевые настройки и проверка TLS не менялись. Полный набор приложения не повторялся, реальный запрос по подписке не запускался.


### T26 — 13 ноября, материалы помощника

полный pytest — 252 passed (114,30 с); отдельный набор T26 — 11 passed; Ruff check/format, qmllint семи QML и diff --check — успешно. Новый набор проверяет UTF-8/BOM, UTF-16, Windows-1251, отдельный процесс чтения PDF, скан/пароль/повреждение, бинарные данные/пустой файл, размер/страницы/суммарный текст, отмену/таймаут, служебный worker без GUI/профиля, повторное разрешение UUID, чужое прямое вложение, общие ссылки без дублей, пропавшую копию и отсутствие пути/инструкций файла в developer instructions.

`RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_file_context.py::test_file_selection_gui_sends_only_checked_pdf -q --basetemp=/tmp/ritm-t26-native`: passed на Cinnamon/X11, подменный адаптер. PDF действительно разбирается локальным процессом; в записанном запросе есть только отмеченный PDF, не общая книга и не файл чужой задачи. До подтверждения дерево неизменно, после — подзадача из текста. Выбор сбрасывается после закрытия, отсутствующая копия не вызывает провайдера. Осмотрены обычный/узкий интерфейсы и черновик. Это программная проверка, не запуск с реальным файлом пользователя или настоящий запрос OpenAI. Все профили временные.

Самостоятельная поставка T02 не обновлялась. Путь subprocess для Nuitka, Windows/Wayland и OCR не проверены. Семь QML, Ruff и diff проверяются перед фиксацией.


### T24 — 13 ноября, чат/история

Полный pytest — 257 passed (125,50 с). После дополнительной проверки границы размера финальный tests/test_chat_history.py — 6 passed (8,81 с). Проверены запись/повторное чтение, 0600, отключение/повторное включение без задней записи RAM, очистка, сохранение прежних байтов при отказе replace, повреждённый файл и отказ хранения при заполнении без ротации. Отключение остаётся доступным у предела размера.

GUI в трёх новых процессах проверяет уточнение с предыдущим проверенным предложением и ручной правкой, чистый контекст новой модели, отсутствие записи при выключенном сохранении, отображение после перезапуска без автоматического запроса, явное продолжение и контекст, отмену удаления/подтверждение, повторный запуск пустой истории и очистку при активном запросе с игнорированием позднего ответа. Задачи не создаются без подтверждения. Для запросов используется подменный адаптер; реальные credentials не читаются.

X11: `RITM_UI_PLATFORM=xcb uv run --locked pytest tests/test_chat_history.py::test_chat_context_history_delete_and_restart_gui -q --basetemp=/tmp/ritm-t24-final-layout`: passed. Осмотрены сообщения и узкое окно 640×480/150%, добавлена проверка отсутствия горизонтального выхода флажков за окно. Первоначальное переполнение подписей устранено переносом; binding loop нового подтверждения устранён явной высотой. Предварительная проверка отмены ожидала сеть раньше загрузки каталога — тест теперь ожидает готовности. Ruff/qmllint/diff прошли. Windows, Wayland, настоящая сеть OpenAI и standalone не проверялись.


## T25 — результат 14 ноября 2026

- Полный набор pytest: 278 passed, 139,19 с (до финального уточнения начала текущего дня, пустого контекста и правок формы). Финальный набор T25: 24 passed, 9,68 с на X11; затем адаптер ChatGPT, прежние черновики и запуск: 54 passed, 17,78 с. Эти числа — отдельные запуски, не сумма уникальных тестов.
- Временный профиль: пересекающаяся занятость объединяется, события и другие задачи занимают время, срок/выходные/прошлое исключены, время без дедлайна/DST рассчитано фактически. Проверены отсутствие оценки/удалённая/завершённая задача, избыток длительности, неподдерживаемые поля, неосведомлённые времена, наложение, нулевая и недостаточная ёмкость.
- SQLite: повтор после нового соединения без дубликатов, изменение задачи/занятости/планового времени отклоняется, искусственная ошибка второго INSERT откатывает весь набор и квитанцию; прошедшее начало отклоняется. Настройки атомарны, отказ записи сохраняет прежний файл.
- QML/Cinnamon/X11: рабочие часы, частичное предложение, действительный ввод правки и блокировка подтверждения до проверки, подтверждение/перезапуск, изменение часов после ответа, отменённый поздний ответ, повреждение часов и явное исправление. Осмотрены /tmp/ritm-t25-final/test_planning_gui_and_restart0/schedule-draft.png и schedule-narrow.png (640×480/150%). Прокрутка позволяет добраться до блоков, кнопки подтверждения/закрытия доступны внизу.
- Ruff check/format, qmllint восьми QML (включая PlanningDialog.qml), diff --check — passed. Личные данные и настоящая сеть не использовались. Реальный запрос расписания ChatGPT, Windows/Wayland и обновлённая standalone-поставка не проверены.


## T27 — результат 15 ноября 2026

- Полный набор: 303 passed, 144,09 с. Начальная регрессия истории/черновиков/расписания: 58 passed. Отдельный набор навыков: 21 passed на Cinnamon/X11, 8,88 с; финальный GUI после исправления ширины/отступов footer: passed, 9,59 с.
- Domain/storage: обязательность и пределы текстов, неверные UUID/Unicode/версия/структура/дубли ID, строгий предел библиотеки, сохранение/повторное открытие, обновление с сохранением соседних записей. Подменённый отказ replace сохраняет исходный файл и удаляет временный; устаревшая правка/повреждённый файл не перезаписываются. Режим 0600.
- Адаптер: create/split/schedule получают только выбранный навык в user input; фиксированные инструкции приложения ограничивают полномочия. Навык не попадает в developer instructions. Поля файлов/истории пусты без выбора; попытки добавить command/files в ответ отклоняются прежним валидатором.
- QML в двух процессах: создать/ошибка обязательного поля/исправить/сохранить дважды без копии/выбрать/отредактировать, сброс прежнего черновика и границы истории. Создание и разбиение не сохраняются до подтверждения; расписание использует тот же выбранный snapshot, смена отменяет его черновик. Выбор при активном запросе блокируется, отменённый поздний ответ игнорируется. После перезапуска библиотека есть, выбранного навыка и автоматического запроса нет.
- Осмотрены /tmp/ritm-t27-final/test_skill_gui_and_restart0/skills-narrow.png и skills-editor-narrow.png, 640×480/150%, тёмная тема; названия с HTML показаны обычным текстом. Прокрутка открывает поля и кнопки, footer находится внутри окна.
- Ruff check/format, qmllint девяти QML (SkillPane.qml включён), diff --check прошли. Только временные профили и подменный провайдер, настоящие запросы/личные файлы не использовались. Windows/Wayland и standalone не проверены.


## T28 — результат 15 ноября 2026

- Полный pytest: 312 passed, 150,23 с. Отдельный набор компаньона на Cinnamon/X11: 9 passed, 7,62 с; финальный GUI при 640×480/150%: passed, 8,20 с.
- Настройки: сохранение и перезапуск enabled/pet/size/position/muted, строгая валидация, отказ replace сохраняет прежний файл, повреждение не перезаписывается загрузкой. Отключённый/вынесенный за экраны прямоугольник корректируется unit-проверкой; это не реальный многомониторный стенд.
- Настоящие X11-клики XTest, с учётом DPR: прозрачное поле пропускает клик нижнему QWidget, изображение перехватывает. Перенос меняет положение и сохраняет его, выбор трёх видов/размеров работает. Меню управляет обычным фокусом и открытием главного окна. Скрытие возвращается таймером, Close выключает персонажа и showAgain его не воскрешает. Новый процесс читает настройки, основной entrypoint завершается от одного SIGINT.
- Осмотрены /tmp/ritm-t28-native-final/test_companion_window_controls0/cat-window.png, dog-window.png, dragon-window.png, companion-settings.png и /tmp/ritm-t28-layout-final/test_companion_window_controls0/companion-settings-narrow.png. Белый фон JPG остаётся частью исходной картинки, поля окна прозрачны.
- `uv build --wheel --offline --out-dir /tmp/ritm-t28-wheel`: passed; в ZIP найдены CompanionWindow.qml и три JPG, побайтно совпадающие с оригиналами. Это проверка Python-пакета, не новая standalone-поставка.
- Ruff check/format, qmllint десяти QML, diff --check — passed. Windows/Wayland, настоящая смена мониторов, fullscreen/реплики/анимации не проверены в T28. Личные данные и реальные запросы ИИ не использовались.


## T29 — результат 15 ноября 2026

- Финальный полный набор: 328 passed, 159,48 с (предварительный — 327 passed). Финальный T29 на Cinnamon/X11: 16 passed, 11,15 с. Показатели относятся к разным запускам, не складываются.
- Чистые реакции: четыре состояния, expiry/общая частота, пауза исключена, отсчёт после продолжения, повторный перерыв, изменение порога/сессии/обратный elapsed, mute/скрытие без очереди, восстановление сессии. Старый companion.json не перезаписывается при чтении, расширенные поля/диапазоны валидируются и переживают перезапуск.
- GUI обычными командами: фокус/пауза при скрытом основном окне, перерыв по управляемому активному времени, последнее дочернее выполнение вызывает joy, refresh не вызывает; завершение фокуса возвращает idle. На X11 создано настоящее временное fullscreen-окно, проверены скрытие, возврат, ручной hidden и enabled=false. Настройки осмотрены при 640×480/150%.
- Отдельный подменный xprop: ошибочный exit не выдаёт stderr/маркер и держит последнее состояние; следующий успех восстанавливает его; зависание обрывается через 700 мс, Qt loop продолжает принимать события, close завершает процесс. Настоящих системных настроек/мониторов не меняли.
- Captures pet-break.png/pet-happy.png в /tmp/ritm-t29-complete/test_reactions_gui_and_fullscr0: проверены Qt/Pillow и цвет пикселя картинки до/после обновления подписи. Артефакт встроенного просмотра не подтвердился в исходных PNG; временные reload/layer/debug скрипты не сохранены. Окно ждёт Image.Ready, тест также ждёт кадр software renderer.
- Ruff check/format, qmllint десяти QML и проверка собственного patch прошли. Чужие правки ISSUES.md не исправлялись этой задачей. Без сети/ИИ/личных профилей. Анимационных файлов ещё нет; Windows/Wayland и новая standalone-поставка не проверены.


## T33 — I34/I35, результат 15 ноября 2026

- Полный pytest: 330 passed, 175,21 с. Финальный набор исправлений на Cinnamon/X11: 2 passed, 10,99 с. Ранние регрессии прежнего календаря/списка также passed. Все профили временные.
- I34 сначала failed на calendarTasks без фильтра, затем passed. Выполненная задача не предлагается для нового блока; при завершении выбранной задачи другая активная не подставляется, save блокируется. Старый блок выполненной задачи редактируется с прежним task ID и увеличенной длительностью; после завершения всех задач независимое событие доступно.
- I35: реальные календарные кнопки, 29 февраля 2028, переход декабря в январь следующего года, QWheelEvent по часам и клавиша по минутам. Проверены итоговая строка со смещением +03:00 и фактическое UTC в SQLite, отмена без изменения неверного текста, очистка необязательного дедлайна, ISO-период, 24:00 и dirty рабочих часов до сохранения. Компонент сохраняет прежний TextField-интерфейс, старые ручные сценарии продолжают проходить.
- Осмотрены date-time-picker.png/date-time-picker-narrow.png в /tmp/ritm-t33-final/test_date_time_picker_and_pers0: светлая/тёмная темы, 640×480/150%, год без группировки, прокрутка к времени и доступные кнопки подтверждения. Ruff check/format, qmllint одиннадцати QML (DateTimeField включён), diff --check — passed.
- T30/T31/T32 отложены пользователем. Самостоятельная поставка, выпускные измерения, Windows/Wayland и реальные запросы ИИ в T33 не выполнялись. Готовность T33 относится к текущим I34/I35; новые пункты требуют отдельного следующего шага.

## T34 — сценарии Pomodoro

- Проверять дефолт 25/5/15, диапазон настроек 1–240 минут и отсутствие изменения длительностей посреди цикла. Четвёртый рабочий интервал ведёт к длинному перерыву, следующий — снова первый.
- Управляемые часы: рабочие паузы и смена задачи сохраняют общий интервал; переработка учитывается до ручного начала перерыва. Перерыв не создаёт рабочие записи; ожидание после его окончания не начинает работу.
- Проверять BEGIN IMMEDIATE: отказ записи снимка откатывает закрытие фокуса, повтор/устаревшая revision не повторяет переход. Пропавшая задача при начале работы не завершает перерыв частично.
- Новый процесс: подтверждённое окончание аварийной рабочей сессии даёт только проверенное время; перерыв восстанавливается приостановленным без добавления времени выключенного приложения. Пауза после lock/sleep применима и к перерыву, возобновление вручную.
- Проверять сохранность задач/истории при миграции v10→v11, полей цикла в резервной копии и восстановлении копий v9/v10. Повреждённый/неполный JSON не сбрасывается автоматически.
- Программные клики в настоящем X11: создание, выбор второй задачи с подтверждением, пауза/продолжение, переработка, начало перерыва, lock, перезапуск, следующий рабочий интервал и подтверждённое завершение цикла. Сигнал окончания один на переход, реальная реплика включённого компаньона, mute/скрытие и подавление обычного предложения перерыва.
- Осмотр обычного окна и 640×480/150%, светлой/тёмной темы: компактная кнопка не разбивает время на части, управление доступно в прокручиваемом окне, footer видим. Проверять ширину панели после переключения компактного вида: Layout.maximumWidth явно не ограничивается естественной шириной единственной кнопки.

Финальный отдельный набор: `RITM_UI_PLATFORM=xcb ... pytest tests/test_pomodoro.py -q --basetemp=/tmp/ritm-t34-visual` — 14 passed (9,18 с). Осмотрены pomodoro-overtime.png, pomodoro-narrow.png, pomodoro-settings-narrow.png в test_pomodoro_gui_and_restart0. Более ранний X11-набор Pomodoro/обычный фокус/реакции — 37 passed (35,05 с), не суммировать с 14 как уникальные тесты. Ruff check/format (122 Python-файла), qmllint двенадцати QML и diff --check пройдены. Финальный полный `pytest -q --basetemp=/tmp/ritm-t34-complete` — 344 passed (189,86 с); журнал /tmp/ritm-t34-complete.log.

Первые прогоны выявили binding loop подтверждения, затем неверное ограничение ширины компактной панели — исправлены; заготовки миграций старых схем обновлены для удаления таблицы v11 перед понижением версии. Проверки callback-сервера требуют разрешения loopback; настоящие запросы к ИИ не выполняются. Windows/Wayland, физический сон, новая standalone-сборка в T34 не проверяются. Тестовое событие блокировки не блокирует реальный рабочий стол.

## T34a — настройка паузы при сне и блокировке

- Отсутствие focus-settings.json даёт False, включая старые профили, без создания файла. True/False сохраняются атомарно, неверные типы/поля/JSON отклоняются без автоматической перезаписи. Искусственный отказ replace сохраняет прежний файл и удаляет временный.
- QML: открыть «Приложение», изменить переключатель, применить и повторно открыть; новый процесс читает прежний выбор. Проверить доступность сохранения на 640×480/150% с прокруткой.
- При False обработчики lock/sleep не ставят на паузу обычную фокусировку, Pomodoro-работу и перерыв. После сдвига тестовых часов на час обычная сессия прибавляет час; Pomodoro показывает переработку/завершённый перерыв, но не меняет этап и не создаёт новую сессию.
- При True прежний D-Bus-сценарий и Pomodoro проверяют паузу, включая занятое хранилище. Проверяется пауза перерыва/остаток после длительной блокировки. Выключение автопаузы/пробуждение не продолжают ручную паузу.
- LinuxPowerMonitor не запрашивает delay-inhibitor при выключенной настройке; подписка на события сохраняется. Новая настройка не меняет выход/аварийное восстановление.

Предварительный набор settings/focus/Pomodoro — 30 passed (29,63 с); тот же набор на X11 — 30 passed (32,12 с). Это разные прогоны, не сумма уникальных тестов. Итоговый полный pytest — 352 passed (196,97 с); журнал /tmp/ritm-sleep-policy-suite.log. Финальное сохранение на узком окне X11 — passed (8,17 с), осмотрены focus-settings-narrow.png/focus-settings-actions-narrow.png в /tmp/ritm-sleep-policy-visual/test_sleep_policy_gui_and_rest0. Изолированные профили, управляемые часы, отдельная D-Bus-шина; физический сон/реальная блокировка не запускались. Windows/Wayland и упаковка отдельно не проверены.

## T35 — мультимодальные материалы, результат 16 ноября

- Полный pytest — 360 passed (212,88 с), /tmp/ritm-t35-suite.log. Совместный T35/T26/черновики на Cinnamon/X11 — 47 passed (31,00 с). Финальный GUI 640×480/150% — passed (11,49 с); числа отдельных прогонов не суммировать как уникальные тесты.
- Подменный OAuth/HTTP: inline input_image/input_file с точными исходными bytes, content input_text сохраняет запрос/историю; store:false/stream:true, нет Files API/автоперехода к другой модели. Неизвестная модель отклоняет бинарный вход до HTTP.
- Python: 5 разных файлов, 8 МиБ/20 МиБ, нештатный файл/symlink/отмена, неподдерживаемый формат и чужой task ID, невалидные изображения и >12 млн пикселей. Поворот 90°, процентная обрезка, размеры копии и неизменность оригинала. Взятие UUID повторно проверяет область доступа.
- SQLite: искусственная ошибка INSERT material_links откатывает дерево/квитанцию; пропавший материал также откатывает. После перезапуска повтор подтверждения не дублирует ссылки. Изменение набора материалов не совпадает с прежней квитанцией.
- GUI: действительный Qt file picker, материалы без отправки, локальный просмотр/поворот/обрезка/сохранение копии, выбор совместимого файла, отсутствие доступа к посторонним вложениям; предпросмотр предложения до записи, блокировка повторной передачи без согласия на уровне Python и диалог QML, отмена/подтверждение, запрос без прежних файлов. Применение добавляет подзадачи и только выбранные материалы, история не хранит data URL/base64 отдельными полями.
- Осмотрены media-preview.png/media-preview-narrow.png в /tmp/ritm-t35-native/test_image_import_preview_rese0, media-files-narrow.png/media-crop-narrow.png в /tmp/ritm-t35-visual/test_image_import_preview_rese0. Светлый/тёмный интерфейс, прокрутка к обрезке, footer доступен. Начальные ошибки теста QJSValue/resize ожидания исправлены; старые GUI-сценарии T26 и черновиков проходят.
- Ruff check/format (130 файлов), qmllint тринадцати QML, diff --check passed. Все профили/документы синтетические, подменная сеть; реальная отправка аккаунту, Windows/Wayland и standalone не проверены. Источники и ограничения — MEDIA_INPUTS.md.

## T36 — поиск и правки задач, результат 16 ноября

- Полный pytest — 380 passed (235,93 с), журнал /tmp/ritm-t36-suite.log. T36/черновики/история на Cinnamon/X11 — 54 passed (30,67 с), финальный GUI — passed (10,67 с); прогоны не суммировать как уникальные тесты.
- Public snapshot содержит все активные корни/потомков и только разрешённые поля, без завершённых корней, корзины и файлов; лимиты числа/размера отклоняют запрос целиком. Проверены сквозные scope/Request и отправка user JSON вместо статических инструкций, отсутствие снимка у прежних режимов.
- Чужие/повторные UUID, неожиданные поля/ключи, ложные типы/даты/веса, отсутствие изменений, конфликт отметок предка и потомка отклоняются. Переименование/выполнение используют прежние правила, новые ветки детерминированы, веса сохраняют 100%, UUID старых пунктов не меняются. Answer не смешивается с правками и не даёт возможности применять.
- Устаревший baseline не перезаписывает параллельную правку; новая генерация видит свежий список. Подтверждённое обновление после повторного открытия базы идемпотентно. Остальные задачи и невыбранные файлы не меняются.
- GUI: поиск задачи, отличной от выбранной в главном окне; ответ без записи, preview, ручное изменение названия/пункта, конфликт и уточнение, запись после подтверждения, поздняя отменённая реакция, история в новом процессе без автоматического запроса. Первый дефект scope кнопки «Продолжить» для нового режима исправлен и покрыт сценарием.
- Осмотрены task-update-preview.png/task-update-narrow.png в /tmp/ritm-t36-visual/test_find_edit_and_stale_updat0 и task-update-editor-narrow.png в /tmp/ritm-t36-native/test_find_edit_and_stale_updat0. Светлый/тёмный вид и 640×480/150%, diff и редактор доступны прокруткой, footer с подтверждением внутри окна.
- Ruff check/format (134 файла), qmllint 13 QML и diff --check passed. Только временные профили/подменные адаптеры, без настоящих ИИ-запросов/личных данных. Windows/Wayland и новая standalone-поставка не проверены. Контракт/границы — TASK_UPDATES.md.


## T37a — read-only Gmail, 16 ноября

Новые tests/test_gmail.py: 43 проверки на подмене сервиса/HTTP. Проверять пагинацию/повторные ID, UNREAD независимо от OR в q, явный охват спама/корзины, исчезнувшие/ставшие прочитанными/исключёнными сообщения. MIME plain/HTML/alternative, кодировки, отсутствие загрузки вложений/внешних ресурсов, отсутствие подстановки snippet. Ключи разных аккаунтов/неизменность fingerprint при смене меток, безопасный repr. Проверять лимиты списка/страниц/текста/HTTP/времени, рекурсивный MIME, повреждённые ответы, отмену до сети и после ответа без частичного результата.

Транспорт: только GET/фиксированный Gmail host/разрешённые пути; запрет modify/attachments/чужих URL/raw, Bearer только в заголовке, запрет redirect, 401/403/429/500/404 без утечки тела ошибок. Никакого настоящего аккаунта или письма. Тесты проверяют предпосылки будущей идемпотентности, не применение почтовых предложений, пока отсутствующее.

Фактически: отдельный набор 43 passed (0,73 с), совместный `pytest tests/test_gmail.py tests/test_assistant_drafts.py tests/test_task_updates.py tests/test_startup.py -q --basetemp=/tmp/ritm-t37a-check` — 93 passed (23,06 с), журнал /tmp/ritm-t37a-check.log. Ruff check/format — passed (137 файлов), diff --check passed. Полный pytest и native GUI в T37a не выполнялись, QML не изменён. Реальные OAuth/API/открытие source_url, Windows/Wayland, упаковка не проверены. Продолжение T37b/T37c и официальные источники — GMAIL.md.


## T37b — вход и окно Gmail, 16 ноября

Новый test_google_auth.py и ui_gmail_scenario.py: JSON Desktop client (включая стандартный старый auth_uri), запрет Web/чужого endpoint, PKCE/S256, минимальные scopes, refresh/отсутствующий новый refresh token, явное локальное restore без сети, истёкший/отозванный вход, отмена/отказ, безопасные ошибки и фиксированный POST токена. Тестировать отдельный сервис keyring по профилям, недоступную запись с честным предупреждением о памяти/прежнем входе и отказ удаления. Конфигурация/письма/токены не должны попадать в профиль/историю/backup.

Настоящий loopback listener с подменным кодом: неверные state/Host и повторные параметры не принимаются, валидный callback без вывода кода, Cache-Control no-store. Настоящий Google не вызывается. Новый UI-сценарий открывает реальный Qt picker, импортирует синтетическую конфигурацию, имитирует отказ браузера/успешный вход, требует отдельное согласие на чтение, проверяет фильтр/просмотр plain text, закрытие/поздний ответ после отмены/удаление подключения и отсутствие секретов в JSON профиля. Светлая/тёмная тема, окно 640×480/150%, footer остаётся внутри окна.

Полный pytest — 440 passed (234,43 с), /tmp/ritm-t37b-suite.log. После уточнения совместимости Google JSON финальный Gmail-набор на Cinnamon/X11 — 60 passed (8,39 с), /tmp/ritm-t37b-final.log; отдельные чистые OAuth — 15 passed (0,22 с), GUI-геометрия — 1 passed (7,59 с). Это пересекающиеся прогоны, не сумма уникальных тестов. Финальные Ruff check/format (142 Python-файла), qmllint 14 QML и diff --check passed. Осмотрены gmail-preview.png/gmail-narrow.png в /tmp/ritm-t37b-native/test_gmail_source_gui0, gmail-body-narrow.png в /tmp/ritm-t37b-geometry/test_gmail_source_gui0. Первый прогон уточнил обработку отмены после callback, имена/квалификацию QML-свойств и порядок завершения тестового GUI; финальные проверки без этих ошибок.

Реальная регистрация Google Cloud, OAuth/почта/модель, отправка писем, Windows/Wayland, новая standalone-сборка не проверены. Тестируется T37b, T37c (создание предложений/дедупликация записи) ещё не реализован. Границы и способ локальной настройки — GMAIL.md.


## T37c1 — предложения и квитанции источников

22 новых проверки test_mail_proposals.py: preview до записи, строгий JSON/время/UUID/тип цели, SourceRef из приложения вместо модельной ссылки, детерминированные ID между запросами и разные аккаунты, создание/изменение существующей задачи/события, сохранение выполнения новых веток и даты завершения, сохранность default T36. Проверять before задачи/события и revision связи против параллельной ручной правки; повтор после открытия БД/одновременное подтверждение, иной payload с тем же request ID. Искусственный отказ INSERT source_links/mail_proposals должен откатывать цель/идентичности/ссылку/квитанцию. Корзина, восстановление, окончательное удаление и удалённое событие не воскрешаются повторным apply. Состояния источника new/unchanged/changed/unavailable; реальный архив v11 и backup v12 сохраняют/восстанавливают знание об обработке на момент снимка.

Полный pytest — 462 passed (235,36 с), /tmp/ritm-t37c1-suite.log. После уточнения preview и заготовки реального v11-архива новый набор — 22 passed (0,99 с). Финальный новый набор + прежние Gmail/T36 GUI на X11 — 24 passed (18,98 с), /tmp/ritm-t37c-native.log. Предварительные миграции/backup/черновики/T36 — 60 passed (25,42 с); числа пересекаются. Финальные Ruff check/format (146 файлов), qmllint 14 QML и diff --check passed. Все данные синтетические, профили временные, сеть/аккаунты не вызываются. Новых QML-экранов нет, личная база не мигрировалась агентом. UI выбора/генерации/применения писем остаётся T37c2, не отмечать его выполненным по Python-тестам. Windows/Wayland/standalone/реальные Google/OpenAI не проверены.


## T37c2 — выбранное письмо/модель/редактор/подтверждение

Новые test_mail_assistant.py/ui_mail_assistant_scenario.py: чистый mail_prompt содержит одно выбранное письмо, публичный snapshot активных задач и связанную завершённую цель, без других писем/корзины/категорий/истории/файлов. Проверяются границы размера/полей, недопустимое смешивание контекстов, фиксированные MAIL_INSTRUCTIONS против пользовательских данных, answer без apply, ссылка на известную/чужую задачу. Снимок пересечений календаря повторно проверяется в транзакции и при устаревании откатывает цель/источник.

GUI в отдельном процессе с синтетическими Google/моделью: отсутствие автозапроса, выбор письма, отказ без согласия, повторное согласие, preview без записи, редактор названия/ветки/листа/весов и события/дат, отдельное подтверждение. Проверены ссылка в detail задачи, сохранение выполнения новых веток, устаревшая ручная правка и свежая генерация, unchanged до вызова модели, уточнение без записи, отмена/смена письма/модели/аккаунта и поздний ответ, пересечение события и новый процесс без автоматического восстановления/генерации. Форма очищается после отмены, текущее время запроса внедрено. Тела писем не попадают в JSON профиля/обычную историю. Реальные ссылки внешнего Gmail в проверках не открываются.

Полный pytest — 468 passed (205,14 с), /tmp/ritm-t37c2-suite.log. Совместный Gmail/T36/ядро/новый поток на Cinnamon/X11 — 65 passed (32,18 с), /tmp/ritm-mail-final-native.log. После уточнения редактора завершённой задачи/события — 6 passed (18,93 с), /tmp/ritm-mail-visual.log; финальные часы/очистка формы/сценарий — 6 passed (18,54 с), /tmp/ritm-mail-final-visual.log. Отдельная очистка GUI — 1 passed (18,86 с). Прогоны пересекаются, не суммировать как уникальные тесты. Финальные Ruff check/format (150 файлов), qmllint 15 QML и diff --check passed.

Осмотрены mail-task-preview.png/mail-narrow.png в /tmp/ritm-mail-final-native/test_mail_assistant_gui_and_re0, mail-event-preview.png/mail-editor-narrow.png в /tmp/ritm-mail-visual/test_mail_assistant_gui_and_re0. Светлая/тёмная тема, 640×480/150%, доступная прокрутка/кнопки. Начальные прогоны уточнили способ отправки тестовых клавиш QQuickWindow и запись правок Repeater в исходный form; финальные сценарии проверяют фактически изменённые названия/веса. Новых ошибок не осталось. Настоящий вход/письма/модель, Windows/Wayland, standalone и пользовательская приёмка отдельно не проверены. T38 cancelled, Telegram-чтение не добавлялось.

## T39b — модель сада и отдельная SQLite

Набор `tests/test_garden.py` — 38 проверок без Qt и пользовательского профиля. Сверяются все 32 PNG plants-v1 по SHA-256/стадиям/грунтам/footprint; сами файлы не изменяются. Геометрия: границы, пересечения, сдвиг дерева поверх собственного основания, все четыре клетки грунта, третий ствол только в инвентаре, предел 80 клеток и сохраняющийся после продажи milestone. Экономика: дроби без float, сложность/веса/минимум, утверждённые цены и полные дозы, недостаточные средства, сохранение стадии и возврат только половины базовой цены. Декор остаётся в инвентаре до утверждения footprint.

Временная база: точный кошелёк и предметы после нового процесса, отдельный application_id/v1 и отказ открыть основную tasks.sqlite3, повтор UUID/ключа начисления, другой payload, устаревшая ревизия, повтор покупки после продажи. Два конкурентных соединения в разных потоках дают одно списание/один предмет; отдельный subprocess проверяет перезапуск. Отказ вставки квитанции откатывает покупку, начисление и рост вместе с удобрением/кошельком/revision. Повреждённый JSON/кошелёк/неполный снимок, более новая схема и другой месяц не сбрасывают файл; сравниваются исходные bytes.

Первый общий прогон выявил прежнюю ошибку пустого состояния Gmail: без assistant sourceState.selected был undefined и присваивался int в MailProposalPane. Отдельный сценарий оформления воспроизвёл ошибку; добавлен selected=-1 в fallback GmailPane. Проверки не ослаблялись. Совместный garden/appearance/desktop/ui_fixes: 47 passed (24,31 с). Настоящий Cinnamon/X11: оформление с перезапуском + Gmail на подмене — 2 passed (12,92 с), осмотрены appearance-narrow.png и gmail-narrow.png при 640×480/150% в /tmp/ritm-t39b-native. Это регрессия прежнего интерфейса; вкладки сада ещё нет.

Реальные награды/лимит времени/долг/отключение проверяются в T39c, месячная ротация/избранное/backup — T39e. Windows/Wayland и standalone в T39b не проверены. Настоящие Google/ИИ, платные вызовы и пользовательские данные не использовались.

Финальный полный прогон: 506 passed (216,44 с), /tmp/ritm-t39b-complete.log. Ruff check/format — 162 Python-файла без ошибок, qmllint всех 15 QML — без вывода/ошибок, diff --check passed. Числа отдельных прогонов не суммировать.


## T39c1 — журнал оплаты времени

`tests/test_garden_rewards.py`: 28 новых проверок, вместе с T39b — 66 passed (1,10 с). Управляемые часы и явные часовые пояса, временные SQLite и отдельный процесс. Проверены: старое время до включения, несколько полуоткрытых окон, выключенный период/поздняя ручная запись, расчёт до выключения, остаток через паузы/сутки/перезапуск, общий предел 12 ч и исключение неоплаченного превышения из долга, удаление оплаченного и неоплаченного времени, долг через день/месяц/новый процесс, повтор снимка, перевод часов назад. Сутки Europe/Berlin на переходах 23/25 ч делятся по настоящим местным полуночам.

Хранилище: повтор UUID/другой payload/устаревшая revision, конкурентные соединения с одной оплатой, искусственный отказ квитанции с откатом журнала/кошелька/revision и безопасным повтором. Миграция v1→v2 сохраняет кошелёк/имущество/прежние квитанции; несовпадение месяца и отказ миграции не меняют bytes базы. Повреждённый журнал не сбрасывается. Неверные интервалы/переключатель/часовой пояс/откат часов оставляют снимок и журнал прежними.

Это проверка внутреннего протокола по согласованным снимкам интервалов; настоящий TaskStore/worker и выполнение задач ещё не подключены (T39c2–T39c3). Перерывы/аварийные интервалы должен отбирать будущий адаптер. Графика/QML не менялись, ручной осмотр не проводился. Основной профиль, настоящие Google/ИИ/платные запросы, Windows/Wayland и standalone не использовались.

Полный итоговый pytest — 534 passed (227,77 с), /tmp/ritm-t39c1-suite.log. Ruff check/format — 167 Python-файлов без ошибок, diff --check passed. Отдельные прогоны не суммировать как уникальные тесты. QML не менялся; qmllint/новая ручная проверка UI не выполнялись.


## T39c2a — журнал источника и доставка между базами

`tests/test_garden_events.py`: 20 новых проверок на настоящих временных TaskStore/GardenStore. Смешанный набор garden/source + старые миграции календаря/навигации: 132 passed (20,04 с). Проверены согласованный baseline без старых наград, последовательность быстрых отметок/снятий выполнения, ручное время/правки/долг, живой checkpoint/пауза/продолжение/переработка, подтверждённое аварийное окончание, исключение перерыва Pomodoro, выключенный период и поздняя ручная запись.

Отказ журнала откатывает задачу/фокус/первую подписку. Отказ квитанции сада сохраняет событие в основной базе и откатывает зеркало/курсор/время/кошелёк; повтор платит один раз. Новый процесс доставляет оставшееся событие. Два получателя с независимыми соединениями не повторяют выплату. Архивирование/восстановление корня помечены, окончательная очистка времени формирует долг. Замена источника, откат истории, другая ветка на том же курсоре, неверный before задачи и неизвестный тип события останавливают обработку без частичной записи. Проверены запрет смешивать прямой протокол T39c1 с подключённым источником и отказ автоматически привязать уже использованный автономный журнал.

Миграции tasks v12→v13 и garden v2→v3 сохраняют данные/квитанции, старый backup v12 читается, новый backup v13 сохраняет UUID и события источника. Подготовительные данные старых downgrade-проверок обновлены: новые таблицы удаляются там, где старая версия моделируется из текущей. Первые проверки выявили вложенный BEGIN при чтении baseline; исправлено чтением корней в уже открытой транзакции. Первый полный прогон: 546 passed/6 failed из-за ошибочного удаления несуществующих новых таблиц в трёх базах, которые сразу создавались в старом формате; подготовительные данные исправлены, отдельные v1/v2/v3 проверки прошли.

QML/графика и обычный запуск сада не менялись; нового ручного осмотра интерфейса/qmllint не было. Данные пользователя, настоящие Google/ИИ и платные запросы не использовались. Windows/Wayland/standalone не проверены. Backup двух баз вместе и подключение worker к обычному профилю остаются T39c3; бонусы завершения — T39c2b.

Итоговый полный pytest — 554 passed (230,57 с), /tmp/ritm-t39c2a-complete.log. Ruff check/format — 172 Python-файла без ошибок, diff --check passed. Числа отдельных прогонов не суммировать.


## T39c2b — принадлежность оплаты и надбавки

`tests/test_garden_payments.py`: 29 новых проверок. Совместный garden-набор — 115 passed (8,53 с). Проверены эталонные 240+24 монеты за 2 ч, ветки 60/40 с точными 14,4/9,6, второй уровень без отдельной награды, минимальные доли с суммой ровно 5, остаток разных корней 2+3 минуты → 4/6 монет. Общий дневной предел распределён между корнями; долг не создаёт повторно оплаченной базы другого корня; сокращение неоплаченного остатка сохраняет правильную принадлежность оставшихся частей.

Повторы/смена сложности/весов/дерева, удаление оплаченной ветки и добавление новой, оплаченный корень с последующим созданием детей и нулевой вес не дают повторно оплатить уже награждённую долю. На корень не больше 100%; каждый claim содержит сохранённые вес/сложность/базу/сумму. Старое завершение/baseline/восстановление и выключенный период не оплачиваются задним числом. Новое время после минимальной награды не пересчитывает её. Новый процесс проверяет и claims, и остаток разных корней через границу месяца. Отказ записи квитанции откатывает бонус/claim/курсор; повтор платит один раз.

Миграция v3→v4: восстановление распределения по всей проверенной истории не меняет деньги/купленное имущество и не выдаёт старые надбавки. Пропавшая квитанция, изменённое событие, другой исторический часовой пояс и отказ записи сохраняют прежнее состояние; повтор после исправления успешен. Callback с ретроактивными claims отклоняется. Повреждённые суммы observed/pending/paid и условия claims отклоняются при открытии без сброса файла.

Единственное падение первого совместного набора — прежнее ожидание нулевого бонуса в сценарии быстрых отметок: после реализации он правильно выдаёт один минимум 5 монет. Ожидание обновлено с сохранением проверки повторов/последовательности. QML/графика/основная схема v13 не менялись; ручной осмотр/qmllint/Windows/Wayland/standalone не выполнялись. Основной профиль, настоящие Google/ИИ и платные запросы не использовались.

Итоговый полный pytest — 583 passed (270,54 с), /tmp/ritm-t39c2b-suite.log. Ruff check/format 174 Python-файла, diff --check passed. Прогоны не суммировать как уникальные проверки.


## T39c3a — достижения и постоянные темы

`tests/test_garden_achievements.py`: 29 новых проверок. Совместный garden-набор — 144 passed (13,04 с). Проверены 100 монет знакомства/300 первой новой задачи один раз, отсутствие наград за baseline/прежнюю работу/старый статус/восстановление/выключенный период, уникальные корни вместо подзадач и защита повторного учёта UUID в новом месяце.

Месячные цели 5/15/30 задач и оплаченных часов, обе линии вместе не более 1000 монет; постоянные открытия space/jungle не дают отдельную валюту и сохраняются. Часы берутся из новой базовой оплаты, без долга/неоплаченного остатка/перерывов/превышения дневного предела. Удаление оплаченного времени не отнимает достижение; последующая работа в погашение долга не увеличивает его часы. Проверены местный месяц события, поздняя ручная запись и остаток через ноябрь/декабрь.

Отказ записи welcome, первой задачи и месячного порога откатывает вместе достижения/время/кошелёк/курсор; повтор платит один раз. Новый процесс сохраняет прогресс. После первой награды режим без учёта достижений не может обработать новые события. Миграция v4→v5 сохраняет имущество/деньги/журнал и не пересчитывает прошлую историю; несовпадение месяца не меняет bytes. Подготовка прежних v1/v2/v3 заготовок дополнена удалением новой таблицы. Повреждённые флаги/суммы/пороги/темы/JSON/повторные поля и пропавший singleton отклоняются без сброса. Telegram-награда отсутствует до T41.

Обычный профиль/настройка/worker/ограничение выбора тем ещё не подключены. QML/графика не менялись; нового ручного осмотра/qmllint/Windows/Wayland/standalone не было. Профили временные, часы управляемые; настоящие Google/ИИ и платные запросы не использовались. Backup обеих БД и пользовательское включение — T39c3b–T39c3c.

Итоговый полный pytest — 612 passed (273,98 с), /tmp/ritm-t39c3a-suite.log. Ruff check/format 176 Python-файлов, diff --check passed. Прогоны не суммировать как уникальные проверки.

## T39c3b — парные копии и recovery

Новый tests/test_profile_backup.py — 22 проверки: кошелёк/стадия растения/достижения/материалы и общие ссылки после restore, недоставленные события с однократной оплатой, отказ старого пакета после смены поколения (в том числе cursor=0), старый task-only архив с сохранением совместимого сада и отказ при более новом курсоре, создание сада в пустом профиле, WAL и конкурентный писатель между снимками.

Отдельные процессы завершаются через os._exit после публикации сада, основной БД и committed-маркера; новый процесс возвращает прежнюю пару либо сохраняет полностью подтверждённую новую. Повторный обрыв recovery и частичная очистка страховочных файлов также повторяемы. Проверены disk-failure с откатом и удалением только новых вложений, повреждённый план без сброса/удаления сторонних файлов, mutex против чужой ещё работающей операции, startup-worker до открытия хранилища, очистка после commit, несовместимая пара из по отдельности валидных БД, миграция v5→v6 без изменения денег/claims/достижений.

Отдельный zero-cursor сценарий сначала воспроизвёл принятие старого begin-пакета; garden_source_binding v6 закрывает этот случай, законное первое событие нового поколения работает. В GUI-заготовке исправлена проверка количества сохранённых задач: завершённый seed скрыт активным фильтром, поэтому отмена/restore проверяются по реальным строкам базы. Фильтры предупреждений не ослаблялись.

Предварительный смешанный профиль/backup/garden-набор — 169 passed (45,68 с); финальные миграция/нулевой курсор отдельно — 2 passed (0,77 с). Native Cinnamon/X11: парное подтверждение/обычная копия — 2 passed (12,42 с). Осмотрены paired-backup.png и paired-backup-narrow.png в /tmp/ritm-t39c3b-native/test_paired_backup_confirmatio0: светлый обычный и тёмный 640×480/150%, состав копии назван, кнопки видимы и доступны. Копия создаётся кнопкой, отмена не меняет данные, подтверждение возвращает обе базы. Не суммировать эти прогоны как уникальные проверки.

Ruff check/format 181 Python-файл, qmllint всех 15 QML, diff --check passed. Основной профиль/Google/ИИ/платные запросы не использовались; все данные синтетические/временные. Windows/Wayland/новая standalone-поставка не проверены. Функция включения сада/worker ещё ожидает T39c3c.

Итоговый полный pytest — 634 passed (315,86 с), /tmp/ritm-t39c3b-suite.log. Прогоны не суммировать как уникальные проверки.

## T39c3c — worker, включение и темы

Новый tests/test_garden_runtime.py — 14 проверок: отсутствие подписки/базы по умолчанию, welcome/первая новая задача один раз, сохранённое выключение/новый процесс, живые 10 минут до выключения и 5 после без компенсации двухчасового промежутка, внешняя очередь/надбавка, отказ пересоздавать отсутствующий/повреждённый сад, повтор после отказа квитанции и после первой зафиксированной подписки, местный месяц создания без неявной ротации.

Пять Qt-сценариев ui_garden_runtime_scenario.py проверяют работу на отдельном от UI потоке, реальное включение кнопкой, 240+24 монеты за 2 ч/сложность 5 перед завершением, отдельный таймер/выключение/ошибку/повтор без потери задачи, отсутствие startup/exit-checkpoint до аварийного review, restore более раннего кошелька/достижений/revision, совместимость прежней темы и запрет нового закрытого выбора. Старый сценарий оформления получает открытия через реальные задачи/интервалы (garden_support.py), без изменения кошелька/achievement JSON.

Предварительный смешанный набор: 108 passed/1 failed (83,84 с). Старый paired-backup GUI ожидал после restore кошелёк, прочитанный уже ПОСЛЕ новой задачи: теперь она законно получает 300 монет. Заготовка исправлена: запоминается состояние копии; отдельно проверяется +300 после создания/отмены и исходная сумма после подтверждения restore. Отдельная проверка passed (8,55 с), native — passed (7,90 с). Ранние ошибки новой GUI-заготовки (неверное имя кнопки и клик до переразмещения Flow после resize) исправлены без изменения проверяемого поведения; live-сценарий passed (9,31 с).

Native Cinnamon/X11: четыре новых сценария и прежнее оформление с перезапуском — 5 passed (32,09 с). Осмотрены garden-settings.png, garden-settings-narrow.png, garden-theme-locked.png в /tmp/ritm-t39c3c-native/test_garden_worker_gui_live_0: обычная светлая форма и 640×480/150% тёмная, прокручиваемый текст/доступный переключатель/кнопки/условие закрытой темы. Данные временные и синтетические. Windows/Wayland/новая standalone-поставка, физический сон и настоящие Google/ИИ не проверялись. Новые награды не включались в личном профиле.

Полный итоговый pytest: 648 passed (337.61 с), /tmp/ritm-t39c3c-final-suite.log. Предварительный полный набор до последнего closing_restore — 647 passed (340,75 с). Ruff check и format --check (187 Python-файлов), qmllint 15 QML и diff --check пройдены. Прогоны не суммировать как уникальные проверки.

Финальная проверка выхода во время restore: завершение очереди не зависит от устаревшего UI-снимка. Worker сбрасывает собственный флаг доверия при startup/restore; queued close не подтверждает часы архивной активной сессии. Новый closing_restore Qt-сценарий прошёл отдельно (3,01 с). Последний live-сценарий дополнительно проверяет OSError и неожиданный RuntimeError получателя: оба не мешают сохранению задачи, повтор успешен; native 1 passed (7,90 с). После этой правки итоговый полный прогон — 648 passed (337.61 с), /tmp/ritm-t39c3c-final-suite.log. Closing_restore также прошёл native X11: 1 passed (2,04 с).

## T39d1 — геометрия декора и подготовка графики

tests/test_garden_scene.py добавляет 18 проверок: соответствие клеток/грунтов декора манифесту и rock→stone, загрузка Qt всех 98 PNG/неизменяемость каталога, направление/граница/обе клетки скамейки, запрет воды/пересечений, смешанная трава/грядка, четыре вида декора с повтором UUID/перемещением/возвратом/защитой грунта/отказом роста и продажи, SQLite-перезапуск и парный restore размещённой скамейки. Декор не меняет 80 клеток/прогресс растений. Старое ожидание отказа размещать декор в test_garden.py заменено проверкой принятого размещения и неизменности исходного снимка; цены/запрет роста проверяются как раньше.

Проекция проверяется на границах пустого участка 640×328, обратном выборе всех 100 центров/исключении боковины/некорректного ввода, масках по осям, порядке water_soil→water_grass, внутренних углах и отсутствии внешних берегов. Проверены центры основания дерева/скамейки, ID обоих занятых ромбов, порядок отрисовки независимо от порядка предметов. Повреждённый/отсутствующий PNG, недопустимая привязка и неполный набор отклоняются. Иллюстративный scene-layout переводится из map[x][y] в модель; все предметы проходят правила (21 клетка растений, 16 взрослых). Получены и осмотрены garden-scene.png и garden-reference-2x.png: фактическая сцена из новых данных, без изменения графики. Это визуальная проверка проекции, не нового QML-интерфейса.

Совместный набор: 92 passed (54,84 с), /tmp/ritm-t39d1-combined.log. Офлайн wheel собран в /tmp/ritm-t39d1-final-wheel; scripts/check_garden_wheel.py устанавливает его в отдельную временную папку, __file__/ресурсные пути принадлежат установленному пакету. Все 98 изображений декодированы Qt, выбор 100 клеток проверен из кириллической папки вне репозитория. Состав: два манифеста и 99 игровых PNG (98 используемых + вспомогательная трава), без sources/review/references/design/probe. Подмены отсутствующих файлов репозиторием нет.

Ruff check/format 191 Python-файл и diff --check passed. Итоговый полный pytest: 666 passed (347.37 с), /tmp/ritm-t39d1-suite.log. Не суммировать прогоны как уникальные проверки. QML не менялся, нового qmllint/ручного GUI/X11/Windows/Wayland/Nuitka не было. Профили временные, настоящие Google/ИИ/платные вызовы/личные данные не использовались. Схемы v13/v6 и зависимости без изменений. Поле/магазин/инвентарь в интерфейсе — T39d2.

## T39d2 — редактор поля, магазин и инвентарь

tests/test_garden_editor.py добавляет 8 проверок. Чистая модель: реальная стадия/миниатюра собственного предмета и взрослая магазина, точная доступность при дробном балансе/дозе, отображение вниз до сотых без изменения кошелька, целая котировка удобрения и отклонение неверного ввода, preview всего основания без записи. Два случая парного restore проверяют отказ старого поколения внутри execute при совпавшей revision и даже наличии прежней квитанции.

Четыре режима ui_garden_editor_scenario.py используют реальные временные TaskStore/GardenStore и QML: явное включение/ленивая загрузка ресурсов в другом потоке; покупка побега/списание/посадка; защита занятого грунта/вода для кувшинки; граница дерева/отмена Escape/инвентарь; две клетки скамейки; покупка 28 удобрения/все четыре стадии/возврат на поле; отмена и подтверждение продажи/возврат ровно 40; зум и nearest sprites; отключение/повторное включение без потерь. После edit запускается новый процесс на том же профиле: сохранены виды/координаты/запас/тёмная тема/150% и рабочий Loader.

Отказ после реального commit моделируется OSError: неизменяемый конверт сохраняется, новое действие блокируется, повтор подтверждает прежний результат без второго списания. Внешнее изменение кошелька даёт безопасный конфликт revision с обновлением. Restore отменяет прежнее выделение/размещение по UUID поколения. Ошибка ресурсов сохраняет деньги и выключает отрисовку, явный повтор чинит представление. Изменение одних монет не посылает gardenSceneChanged. Уход со страницы очищает сцену/кеш. Прежний прогресс проверяется в отдельном диалоге.

Предварительно 8 passed (43,06 с), с перезапуском/точным отображением 8 passed (47,29 с); смешанный набор 73 passed (119,14 с). Native Cinnamon/X11 editor/runtime/appearance: 10 passed (74,38 с), после resize/перезапуска editor 4 passed (41,33 с). Ранний sale Dialog имел binding loop implicitHeight: исправлен явным размером, предупреждения не подавлялись. Осмотр показал пустую область после resize: исправлены центр/смещения, добавлена проверка фактических зелёных пикселей поля. Отдельный edit+reopen прошёл offscreen (29,62 с) и native после финального вида (27,08 с). Прежний progress отдельно native passed (4,11 с).

Осмотрены окончательные garden-editor-wide.png, garden-editor-narrow.png и garden-editor-drawer.png в /tmp/ritm-t39d2-review-native/test_garden_editor_gui_edit_0: светлый 1280×900 и тёмный 640×480/150%, поле действительно видно/перемещается, каталог/инвентарь читаемы, кнопки доступны, drawer перекрывает поле. Это работающий UI на временном профиле, не статичные макеты. Исходная графика/манифесты/темы пользователя не изменены.

Ruff check/format 196 Python-файлов, qmllint 16 QML и diff --check passed. Итоговый полный pytest: 674 passed (399.86 с), /tmp/ritm-t39d2-suite.log. Прогоны не суммировать как уникальные проверки. Новые схемы/зависимости/платные вызовы/реальные Google/ИИ/личный профиль не использовались. Windows/Wayland/Nuitka не проверены. Подробные месячные достижения и финальная проверка доступности — T39d3.

T39d2: wheel /tmp/ritm-t39d2-wheel повторно собран офлайн и установлен scripts/check_garden_wheel.py вне репозитория: 98 PNG/100 клеток проверены; наличие и точные bytes текущих GardenPane.qml/Main.qml/ui/garden_editor.py проверены в архиве. Лог /tmp/ritm-t39d2-wheel-check.log. Самостоятельная поставка не пересобиралась.


## T39fix1 — первый запуск сада без системной IANA-базы, 21 ноября

Воспроизведение по сообщению пользователя (коллега запускает Windows):
`PYTHONTZPATH='' .venv/bin/python` + настоящий `sync_garden(..., enabled=True)`
на пустом временном профиле вызывает `ZoneInfoNotFoundError` ещё до создания
`garden.sqlite3`. Обычный прежний набор runtime: 14 passed (33,37 с), поэтому
системная база Linux скрывала отсутствие зависимости. Четыре новые проверки
до исправления: 4 failed (1,69 с), `/tmp/ritm-garden-portable-red.log`.

Добавлена обязательная runtime-зависимость tzdata (lock: 2026.6). Три проверки
с пустым TZPATH создают базы, подписку/100 монет, новую задачу/300 монет,
покупают растение и открывают тот же профиль отдельным новым процессом:
предмет/кошелёк/местный месяц сохраняются, повторной награды нет. UTC,
Europe/Moscow и America/New_York проверены на границе месяца. Четвёртая
проверка — полный прежний live Qt-сценарий с пустым TZPATH, поясом от Qt
вместо явно заданного UTC и реальным нажатием переключателя. Отдельно
внедрённый ZoneInfoNotFoundError проверяет понятное сообщение/сохранность
задачи и успешный повтор. После исправления: 4 passed (17,37 с),
`/tmp/ritm-garden-portable-green.log`. Исходный минимальный сценарий также
повторно успешен.

Native X11/Cinnamon: portable 1 passed (13,26 с),
`/tmp/ritm-garden-timezone-native.log`. Ruff check/format (196 файлов) и
`git diff --check` пройдены. Офлайн-wheel собран в
`/tmp/ritm-garden-timezone-wheel`, проверено фактическое Requires-Dist tzdata
в METADATA. Это не самостоятельная поставка и не проверка Windows.
Пользовательские профили не открывались, базы не удалялись, схемы прежние
v13/v6, новые награды/подмена пояса UTC не добавлялись.

Совместный итоговый набор `tests/test_garden*.py tests/test_profile_backup.py tests/test_backup.py tests/test_appearance.py tests/test_startup.py`: **219 passed (161,14 с)**, `/tmp/ritm-garden-storage-fix.log`. Полный набор всего проекта повторно не запускался.

## T39d3 — месячные цели, постоянные открытия и клавиатура, 22 ноября

Новый test_garden_progress.py: пустой текущий месяц/шесть целей без записи,
сохранённые claimed и отличие месячного прогресса от постоянных открытий,
граница 29 ч 55 мин / 30 ч без определения статуса по округлённому тексту.
GUI-сценарий создаёт достижения реальными событиями (15 задач, 30 оплаченных
часов за три дня), проверяет новый пустой месяц, выбор прежних 700/1000 монет,
постоянные темы, неизменность кошелька/revision при просмотре, выключение,
ошибку/повтор, новый процесс и восстановление более ранней парной копии.

Новый keyboard-режим прежнего редактора проверяет Shift + стрелки/Enter,
сохранённое основание без списания, Escape без записи и Space для открытия/
отмены подтверждения продажи. Старые edit/failures/restore/resources повторно
проверены с новым диалогом; операции поля/магазина/инвентаря, старые сценарии
runtime/достижений/геометрии/копий/тем тоже пройдены.

Предварительный UI-набор: 11 passed/2 failed (90,22 с). Исправлены заготовки:
hover приходит в Python как dict; большой restore требует ожидания завершения
worker дольше общего 10-секундного ожидания GUI. Следующая проверка обнаружила,
что заготовка ищет кнопку сада на странице задач: успешное восстановление
штатно возвращает туда. Сценарий теперь заново открывает сад. Производственные
правила restore не менялись. Совместный прогон начался до этой последней правки:
102 passed/1 failed (174,23 с), /tmp/ritm-d3-combined.log; единственный отказ —
эта заготовка повторного открытия, исправленная и проверенная отдельно.
Финальный test_garden_progress.py: 4 passed (37,41 с),
/tmp/ritm-d3-progress-final.log. Таким образом, все 103 случая совместного
набора проверены успешно по совокупности прогонов; это не один чистый полный
прогон всего проекта. Ранние результаты не суммировать как уникальные тесты.

Native X11/Cinnamon: сначала 4 passed/1 failed (26,94 с; та же заготовка после
restore), включая успешное управление полем с клавиатуры. Финальный GUI
достижений/нового процесса/restore: 1 passed (32,28 с),
/tmp/ritm-d3-native-final.log. Осмотрены реальные PNG широкого светлого окна и
тёмного 640×480/150%, с переносом текста/прокруткой/доступной кнопкой закрытия.

Ruff check/format 199 файлов, qmllint всех 17 QML и diff --check прошли.
Офлайн-wheel /tmp/ritm-d3-wheel установлен вне репозитория: 98 игровых PNG
декодированы Qt, геометрия/100 клеток совпали; байты новых GardenProgress.qml,
garden_progress.py и актуальных GardenPane/runtime совпадают с исходниками.
Схемы v13/v6, экономика и зависимости прежние. Временные синтетические профили,
без личных данных/ИИ/Google. Windows/Wayland/новая standalone-поставка и полный
pytest всего проекта в этом шаге не проверялись.

## D05 — стабильность окна при сохранении фокуса, 22 ноября

Пользователь сообщил о мигании кнопок и скачках при фокусировке на Linux после
объединения дизайна. Исходный семисекундный сценарий с настоящим таймером/садом
воспроизвёл смену новой кнопки задачи #9de0c6 → #3d4949 и enabled=False около
пятой секунды. Ожидание без активного фокуса/сада и наведение без фокуса были
стабильны. Причина: внутренний checkpoint выставлял общий busy и посылал
пользовательский actionSucceeded, из-за которого Main возвращал savedScrollY.

Новый test_focus_stability.py/ui_focus_stability_scenario.py проверяет два
последовательных checkpoint сада/Pomodoro: геометрию/цвет/доступность кнопок,
прокрутку во время фоновой записи, отсутствие пользовательского события,
начисление 110/120 монет по реальному sync, последовательную запись принятого
переименования и отсутствие промежуточного idle перед ним. Третий случай
проверяет прямой close с уже принятой ожидающей командой: название действительно
сохраняется в SQLite до финального checkpoint. Барьер на границе настоящей
операции делает проверку воспроизводимой; записи/суммы не подменяются.

Первое воспроизведение garden дало все нарушения: выключение кнопок, возврат
прокрутки и потерю принятой команды. Во время подготовки заготовка Pomodoro
пыталась начать перерыв до завершения 25 минут, а второй снимок сравнивался
с положением до намеренной прокрутки; исправлены только заготовки. Отдельный
close-сценарий также воспроизвёл потерю ожидающей команды до исправления очереди
при close (1 failed, 6,50 с). Итоговый целевой набор: 3 passed (17,26 с),
/tmp/ritm-focus-stability-final.log. Первоначальный сценарий с настоящим
пятисекундным таймером повторно успешен: кнопки стабильны.

Native Cinnamon/X11: 3 passed (15,28 с), /tmp/ritm-focus-stability-native.log.
После добавления снимков garden отдельно: 1 passed (7,41 с),
/tmp/ritm-focus-stability-native-images.log. Осмотрены focus-stable-before.png и
focus-stable-during.png в его временном профиле: расположение и цвет кнопок
сохраняются, общей загрузки нет. Ruff check/format 204 файла и qmllint прошли.

При общем прогоне обнаружены также существовавшие до исправления несогласования
после merge дизайна. С исходным TaskController из 9f4f938, загруженным из временного
пакета, повторены отказы D04-проверки стилизованного gardenEnabled и возобновления
чата chatResume_1: 2 failed (8,75 с), /tmp/ritm-focus-baseline-merge.log. Текущий
GardenPane также потерял keyboardCell/обработчики Shift+Enter и подробный progress
из ed89e23: это видно в git diff ed89e23 9f4f938 и проверяется отдельно. Эти QML
и состояние пользователя в D05 не меняются; восстановление после merge — D06.

Потеря клавиатуры/подробного прогресса также повторена с исходным TaskController: 2 failed (10,47 с), /tmp/ritm-focus-baseline-garden.log. Временный пакет исходного контроллера и throwaway-сценарий удалены после проверки; журналы сохранены.

Итоговый полный pytest: **682 passed / 5 failed (414,60 с)**,
`/tmp/ritm-focus-stability-suite.log`. Это НЕ зелёный полный прогон. Все пять
отказов воспроизводятся с исходным TaskController 9f4f938:

- test_appearance::test_qml_appearance[dialog-and-garden-layout]: потерян
  стилизованный gardenEnabled (ожидание радиуса Graphite).
- test_chat_history::test_chat_context_history_delete_and_restart_gui:
  отсутствует chatResume_1 после показа прошлых диалогов.
- test_garden_editor::test_garden_editor_gui[keyboard]: потеря обработчика
  Shift/Enter оставляет hover в исходном JS-виде вместо выбранной клетки.
- test_garden_progress::test_garden_progress_gui_and_reopen: GardenProgress.qml
  существует, но старое тело Dialog в GardenPane скрывает подробный компонент.
- test_task_updates::test_find_edit_and_stale_update_gui: контекст чата пуст
  после возобновления; baseline 1 failed (10,03 с),
  /tmp/ritm-focus-baseline-task-update.log.

Тесты не ослаблялись и не исключались из общего прогона. Исправление этих
существовавших несогласованностей — отдельный D06. D05 проверен новыми тестами
и настоящим окном Linux. Windows/Wayland/самостоятельная поставка/физический сон
в этом шаге не проверялись. Все профили синтетические, личные данные/реальные
ИИ/Google не использовались. Временные пакеты baseline удалены; журналов с
секретами и диагностических изменений в production нет.

## D06/D07 — «Сумерки» и восстановление после merge, 22 ноября

Рабочий вариант dusk выбирается через «Вид → Тёмная · Сумерки». Сохранение и
загрузка проверены без подписки/базы сада, прежние ключи и формат theme/scale
совместимы. Новый test_dusk.py/ui_dusk_scenario.py проверяет настоящий выбор,
возврат к Графиту, новый процесс, все пять вкладок, активный сад/достижения,
ошибку пустого названия, фокус и радиус поля, контраст текста по фактической
палитре, меню «Ещё», настройки/помощника, 1160×800/100%, 1300×850/125% и
640×480/150%. Тестовые данные вымышлены; отрисовывается реальный рабочий QML.

D06: GardenPane восстановлен из ed89e23, его обычные Qt-контролы заменены уже
существующими Ritm*, вернулись Shift+стрелки/Enter и GardenProgress. Пять прежних
падений D05 устранены: данные истории чата были целы, но тест кликал по частично
обрезанному флажку. GuiHarness для кликов показывает контрол целиком; для
перетаскивания сохраняет прежнее центрирование, чтобы не менять координаты
событий календаря. Проверки не пропускаются и не ослабляются.

Предварительно оформление/клавиатура/прогресс — 9 passed (71,16 с), история и
правки задач — 2 passed (17,94 с). Первый общий прогон прерван: новая заготовка
reveal сдвигала источник drag календаря; после разделения reveal для кликов и
перетаскивания календарь/история/правки/Сумерки — 5 passed (36,37 с).
Во время подготовки новой проверки QColor границы читался через недоступный
конвертер QQuickPen*: заготовка исправлена на QQmlProperty.read. Продуктовые
проверки и условия доступности не менялись ради успешного теста.

**Итоговый полный pytest: 689 passed (464,85 с)**,
/tmp/ritm-dusk-final-suite.log. Прежние пять отказов проходят; таймерные проверки
D05 также входят в этот набор. Native Linux/Cinnamon/X11: Сумерки и стабильность
фокуса — 5 passed (28,82 с). После уточнения отступов/форм Сумерки отдельно:
2 passed (14,96 с), меню — 1 passed (15,19 с); финальный активный сад/масштабы/
перезапуск — 2 passed (26,43 с). Наборы пересекаются, не суммировать.

После общего прогона два оставшихся стандартных элемента GardenProgress
(месячный ComboBox и footer) приведены к RitmComboBox/RitmDialogFooter. Для этой
последней доводки дополнительно: progress+dusk **6 passed (64,40 с)**,
/tmp/ritm-dusk-progress-polish.log; native Dusk **1 passed (24,66 с)**,
/tmp/ritm-dusk-progress-native.log. Полный набор повторно не запускался после
этих двух локальных визуальных замен.

Осмотрены настоящие native PNG списка/узкой карточки/ошибки формы/«Ещё»/активного
сада/достижений. Итоговые синтетические снимки сохранены в artifacts/dusk-d07/
(локальные, не включены в Git). Ruff check/format 207 файлов, qmllint всех QML и
diff --check passed. Финальный офлайн-wheel:
/tmp/ritm-dusk-release-check/project_ritm-0.1.0-py3-none-any.whl; реально установлен
в /tmp/ritm-dusk-installed/package и запущен вне репозитория из кириллической
папки: dusk/125% загружается, профиль создаётся, сад сам не включается. Игровые
98 PNG/100 клеток установкой wheel проверены прежним check_garden_wheel.py;
включение байтов изменённых QML/Python дополнительно сверено с архивом.

Новых зависимостей/миграций SQLite/правил наград нет; личные профили, API и
настоящие Google/ИИ не использовались. Windows/Wayland/новая самостоятельная
Nuitka-поставка не проверялись. Установленный smoke использует минимальный
контроллер без помощника/планировщика и даёт прежние диагностические сообщения
этих отсутствующих необязательных объектов; native-сценарии используют полный
набор локальных контроллеров. Источники и границы применения Taste/Impeccable —
design/dark/DUSK.md; исполняемые помощники внешних навыков не устанавливались.

## D08 — общая кнопка «Параметры», 22 ноября

Четыре прежних действия («Копии», «Приложение», «Вид», «Компаньон») перенесены
в одно меню во всех темах/размерах. Их обработчики и условия доступности
сохранены, помощник остаётся отдельным. GuiHarness распознаёт прежние четыре
имени и перед кликом открывает «Параметры». В Dusk-сценарии дополнительно
проверены четыре пункта, открытие Space, выбор оформления стрелками/Enter,
Escape с возвратом фокуса и повторное нажатие кнопки при 100/125/150%.

Первый клавиатурный сценарий выявил отсутствие начального фокуса в Menu.open:
1 failed/1 passed (12,39 с). Добавлены focus/currentIndex; повтор — 2 passed
(29,11 с). Основной проверенный набор оформления/Сумерек/приложения/компаньона/
копий/парного restore/стабильности фокуса: **48 passed (115,54 с)**,
/tmp/ritm-parameters-suite.log. После уточнения closePolicy для повторного
нажатия дополнительно **2 passed (27,96 с)**, /tmp/ritm-parameters-toggle.log.
Наборы пересекаются, не суммировать как уникальные тесты.

Native Linux/Cinnamon/X11: исходные dusk 2 passed (27,96 с), итоговый сценарий
с мышью/клавиатурой/повторным закрытием — **1 passed (24,57 с)**,
/tmp/ritm-parameters-final-native.log. Осмотрены реальные меню в широком
1160×800/100% и узком 640×480/150% окне; пункты читаемы и доступны, навигация
занимает меньше места. Снимки только с синтетическими задачами сохранены
локально в artifacts/parameters-d08/. Ruff check/format 207 файлов, qmllint
без предупреждений, diff --check passed. Офлайн-wheel собран, актуальный Main
сверен с байтами в архиве /tmp/ritm-parameters-wheel/.

Полный pytest всего проекта не повторялся для этой локальной правки навигации.
Windows/Wayland/самостоятельная сборка отдельно не проверялись. Правила задач,
SQLite v13/v6, зависимости и личные данные не менялись.

## D09 — компоновка подзадач

25 ноября: `.venv/bin/pytest -q tests/test_task_ui.py` — 15 passed (10,92 с). Native xcb test_qml_task_scenario_and_restart — 1 passed (8,19 с), /tmp/ritm-subtask-layout-native.log. Снимок wide.png осмотрен; заголовки и нижние панели действий разделены. qmllint всех QML без предупреждений, diff passed. Windows/полный pytest не запускались.

## План выпуска, 25 ноября

Согласованы R01–R04, уточнения T30/T31/T41/T42 и RELEASE_CHECKS.md. Это будущие критерии, а не результаты аудита. В этом изменении проверены только согласованность ссылок/задач и git diff --check; тесты приложения не повторялись, код не менялся.

## R01 — первичная проверка репозитория, 25 ноября

Локальная история на ece8ba9: 89 коммитов, 1292 blob/493 пути, совпадений с указанными в REPOSITORY_BOUNDARIES.md шаблонами нет. Проверены также байты бинарных объектов, без визуального обзора всех изображений. git check-ignore: 15 passed. Свежий offline-wheel /tmp/ritm-r01-wheel: 212 записей, запрещённых нет, Main.qml побайтно совпадает. diff --check passed. Runtime/GUI/авторизация/сервер не проверялись этим шагом. T39f отложен пользователем, код эффекта не добавлялся.

Финальный повтор после stop provenance: 599 passed (20,59 с),
/tmp/ritm-offline-stop-final2.log. Дополнительно проверен remote current впереди
локального stopped slot без потери выбранного target/remaining facts.

## T29a — предоставленные PNG-компаньоны, 29 ноября 2026

- Финальный targeted: `UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_companion_animation.py tests/test_companion.py tests/test_companion_reactions.py tests/test_companion_shutdown.py -q` — 31 passed (40,52 с), /tmp/ritm-animation-focused.log. Linux offscreen/software, временные профили. Проверены тайминги/все PNG/три пакета/переходы/статичные позы, реальная смена кадров QML, reduce_motion, перезапуск/скрытие/выключение/drag/focus/reactions/shutdown.
- Expanded с test_pomodoro.py — 44 passed/1 failed (47,23 с), /tmp/ritm-animation-tests-final.log. Сбой `pomodoroPane.width() > window.width() - 100` воспроизведён с исходными platform/companion.py, storage/companion.py и CompanionWindow.qml из HEAD в /tmp/ritm-animation-baseline (5,01 с), /tmp/ritm-animation-baseline-pomodoro-final.log. Это отдельная существующая проблема layout. Первое baseline-воспроизведение остановилось раньше из-за отсутствия JPG в временной копии; после корректной установки исходных JPG получен именно тот же layout failure.
- Первый набор: 30 passed/1 failed — старый GUI assert требовал белого JPG-фона. Обновлён под прозрачную маску и happy-клип; финальный набор выше успешен. Снимок /tmp/pytest-of-slava/pytest-40/test_reactions_gui_and_fullscr0/pet-happy.png осмотрен.
- Ruff check/format шести Python, pyside6-qmllint CompanionWindow.qml и git diff --check passed. Wheel собран через cached hatchling (обычный uv build завершился DNS-ошибкой PyPI). Все 250 manifest/PNG побайтно сверены с wheel; все кадры декодированы Qt из извлечённого установленного пакета вне репозитория. Preview/HTML в wheel отсутствуют.
- Native X11/ручные системные клики, Windows/Wayland/standalone/полный pytest не выполнялись. Проверки маски offscreen подтверждают геометрию QRegion, а не пропуск кликов оконным менеджером. БД/зависимости/личные данные не менялись.

## T29b — облачко реплик над персонажем, 29 ноября 2026

`UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_companion.py tests/test_companion_reactions.py tests/test_companion_animation.py tests/test_companion_shutdown.py -q` — 31 passed (40,55 с), /tmp/ritm-speech-tests.log. Linux offscreen/software, временные профили. GUI дополнен проверками видимости облачка только при реплике, совпадения текста, расположения над PNG и удаления области кликов при истечении; drag/menu/restart проверяются с новыми координатами. Снимок /tmp/pytest-of-slava/pytest-49/test_reactions_gui_and_fullscr0/pet-happy.png осмотрен: реплика над персонажем, названия состояния нет. Ruff check/format трёх Python, qmllint CompanionWindow.qml и diff --check passed. Native X11/Windows/Wayland/ручная системная проверка кликов/полный pytest не выполнялись. Существующие незавершённые изменения updater не редактировались.

## T29c — вертикальная привязка кадров, 29 ноября 2026

Измерение исходных PNG (QImage alpha>128) выявило общий сдвиг 8 px вверх у dragon focus_loop 030–034, dragon/dog idle_2 002, при неизменном холсте 512×512 и DPR=1. Регрессия `test_grounded_frames_keep_anchor` до компенсации: 1 failed (0,26 с), 0 вместо 8 px. После исправления worker считает компенсацию наземных циклов; GUI принудительно проигрывает реальные кадры 001/030/035 и проверяет положение лап через фактический image.y и положение окна. Первая GUI-попытка была некорректна: reduce_motion=True оставлял статичный кадр; после исправления сценария весь набор зелёный.

`UV_CACHE_DIR=/tmp/ritm-uv-cache uv run --locked --no-sync pytest tests/test_companion.py tests/test_companion_reactions.py tests/test_companion_animation.py tests/test_companion_shutdown.py -q` — 32 passed (41,04 с), /tmp/ritm-anchor-final.log. Ruff check/format трёх Python, qmllint CompanionWindow.qml и diff --check passed. Временные профили, offscreen/software; XOpenDisplay(:0) недоступен. Native X11/Windows/Wayland/ручное подтверждение исправления на пользовательском desktop/полный pytest не проверены. PNG и настройки не переписаны.

## Linux release candidate — 30 ноября 2026

Базовый revision `32c07dc`; автономные источники `Ritm-desktop/src`.
Широкий набор (без sync/Windows/cloud lifecycle и capture=True GUI):
979 passed, 1 failed, 7 deselected (982,42 с). Ошибка теста dev-эталона сада
исправлена: тест читает `assets/garden/environment-v1/review/scene-layout.json`
из checkout, не из runtime-комплекта; затем весь `test_garden_scene.py`
18 passed (1,48 с). Runtime приложения этой правкой не менялся.
`test_release_inputs.py` + `test_install_linux.py`: 51 passed (6,21 с).
Native X11, offline: сценарии задач/повторов с restart, capture=False,
2 passed (21,32 с). Профили временные, без реальных аккаунтов.

Подготовленный набор `c760a2057919`: 529 файлов, schema tasks=25/garden=7,
MIT включён. `check_prepared.py`: Qt декодировал 359 изображений, сад и три
анимационных компаньона; изолированный smoke passed, inputs не изменены.
Предупреждения null-сигналов в smoke относятся к отключённым помощникам.
Guard вариантов: 512 full / 488 offline. Ruff и diff --check изменённых
агентом файлов passed; чужой README с прежними пробелами не изменялся.

Конечные результаты бинарного комплекта, установщика, архива, проверок
секретов и ограничения публикации — в `LINUX_BUILD_REPORT.md`.

Итог этого шага: исправлен обнаруженный на настоящем bundle запуск установщика
(создание __pycache__ ломало inventory). Новый CLI-регрессионный тест сначала
упал, после исправления packaging-набор: 52 passed (6,83 с). В итоговом наборе
`a9629004aaf5` изменён только helper, все 490 runtime src/vendor inputs и hash
Nuitka-бинарника совпадают с полной компиляцией `c760a2057919`.
Установка/reinstall/custom Unicode profile, launcher, desktop-file-validate,
отказ schema=999 без изменений, удаление ярлыка/тестовой программы passed.
Перенос, native X11 binary smoke/TXT/PDF и Ubuntu 24.04 без Python/Qt/сети passed.
На инструментированной QML-копии compiled backend CRUD/subtasks/regular/calendar/
focus/garden/theme/backup + persisted SQLite passed; production не изменён.
Проверены SHA-256, все 3791 файла и распакованный архив, 0 запрещённых путей
и 0 кандидатов секретов. Повторный исходный/history scan: 516 файлов/2548 blob,
0 кандидатов. pip-audit 2.10.1: 26 distributions, 0 alerts/0 skipped;
нативные Qt advisories и сторонние лицензии остаются отдельно. Подробности,
системные требования, измерения и ограничения — LINUX_BUILD_REPORT.md.


## Пересозданный автономный комплект — T30v1

30 ноября: `Ritm-Decktop` вместо `Ritm-desktop`, отдельный Git. Проверены
`test_desktop_variants.py`, `test_release_inputs.py`, `test_install_linux.py`:
55 passed. Guard принимает переоформленный JSON, отклоняет изменение Python
и содержимого манифеста; также проверяет общую `packaging/LINUX.md`.
Реальный guard: 512 full / 485 offline runtime inputs.
Prepare-only создал `51b240fc5bd1`, 526 файлов; assets/pets/*.jpg отсутствуют,
README_BUILD побайтово совпадает с packaging/LINUX.md. Qt декодировал 356
изображений, сад и 3 анимации; isolated smoke/inputs unchanged и deploy dry-run
passed. Ruff/format/diff passed. Полная новая компиляция, обновление готового
архива и Windows-запуск этим шагом не выполнялись. Общий helper выбирает
WINDOWS.md на win32, LINUX.md на остальных поддерживаемых платформах.

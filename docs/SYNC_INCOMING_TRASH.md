# Входящие ordinary удаления и prune — T41c5e

29 ноября: atomic incoming apply теперь поддерживает user_deleted обычного
корня и удаление веток первого/второго уровня. Schema tasks v23/garden v7 и
зависимости прежние. Pure preview/pending guards и пересчёт под BEGIN IMMEDIATE
сохраняются; новые возможности не подключают transport/UI/сервер.

## Один механизм корзины

TaskStore.archive_node использует private _archive_node с требованием активной
транзакции. Incoming вызывает тот же owner внутри своей transaction под
origin=incoming. Сохраняются прежние trash before/after snapshots, kind, node_id,
положение и правила восстановления весов. Manual path сохраняет прежнее поведение.

Перед записью нового дерева incoming архивирует topmost удалённые ветки: целый
первый уровень вместе с items либо отдельные исчезнувшие items у оставшегося
родителя. Новые поля и остальные branches затем записываются обычным writer.
Restore через TaskService сохраняет последующие правки других полей; старые
файлы/material links не перемещаются и не удаляются. User restore создаёт обычное
исходящее намерение; разрешение foreign epoch conflicts остаётся отдельным шагом,
архивирование не снимает защиту старой очереди автоматически.

Root archive скрывает linked work_blocks через отсутствие активного владельца,
но физические rows, task identities, даты, focus/file owners и содержимое файлов
остаются. Canonical UUID переводится обратно в local owner до архивирования.
Повторный snapshot не создаёт вторую trash entry. Remote restore не удаляет
старую историю корзины.

## Поколение удаления и атомарность

User deletion и prune требуют нового delete_epoch относительно APPLIED baseline
И verified applied OWN effects из immutable queue. Outgoing cache сам по себе
не является подтверждением применённого состояния. Возврат исчезнувших nodes,
известных через node markers или local trash, тоже требует нового root epoch;
обычный новый snapshot с прежним counter не оживляет удалённый node.

Каждый промежуточный prune write помечен restore_event=True для garden mirror:
если при удалении одной ветки root временно стал completed, а финальное дерево
добавляет новую незавершённую ветку, промежуточного garden award нет. Новые
completed flags финального DTO всё ещё ожидают completion ledger, весь batch
остаётся blocked. Существующие награды/фокус не списываются при удалении.

Trash, nodes, completion dates, presence, garden source events, received cache
и applied snapshot коммитятся вместе. SQL failure в trash/node delete/applied
write либо на второй ветке откатывает весь набор. Нет outbox/category/block echo;
immutable bytes и квитанции старой очереди сохраняются.

## Календарь и оставшаяся граница

Для известного опубликованного linked block root deletion требует explicit
block marker в полном снимке; отсутствие/живое тело не выдаётся за подтверждение
каскада. Новый live block нельзя записать к одновременно удаляемому root.
Block user-delete вместе с root не удаляет физический локальный interval.

При remote root restore старые linked rows не показываются автоматически,
если snapshot ещё содержит user_deleted block marker или не определяет их
состояние. Такой batch ждёт полного/разрешённого calendar состава. Live restored
DTO либо retention marker однозначны. Local explicit restore сохраняет прежнее
поведение возврата связанных blocks. Independent calendar/category archive,
orphan captions, regular/history lifecycle, initial conflict choices и remote
completion ledger всё ещё не завершены. Также остаётся проверка capture-base
provenance для новых локальных команд после входящего foreign epoch: нельзя
просто разрешать rebase прежних frozen запросов.

## Проверки

Focused lifecycle/source/files/trash: 60 passed/2 GUI deselected (7,15 с),
/tmp/ritm-incoming-trash-final-proof.log. Expanded 1071 passed/11 deselected (98,22 с), /tmp/ritm-incoming-trash-verified.log.
GUI Linux offscreen корзина/вложения/backup: 3 passed (22,21 с),
/tmp/ritm-incoming-trash-gui.log. Native X11 корзина/вложения: 2 passed (15,05 с),
/tmp/ritm-incoming-trash-native.log. Ruff check/format 6 Python и diff passed.
Старые attachments v6/v7 и cleanup v8 fixtures исправлены общим helper: они
раньше оставляли таблицы v14+ и не представляли заявленную старую схему.
Production migration не ослаблялась. Windows/manual/full app suite не проверены;
все profiles/files синтетические и временные, без сети/аккаунтов.

# Третий блок: приём, объединение и локальная история

T41c5e: реализация desktop storage/application завершена. Сети, регистрации,
фонового runtime и экрана подключения здесь нет: это четвёртый блок. Пятый —
сквозная приёмка двух подменных клиентов. Сервер начинается после локального T41c.
Актуальный план собственной регистрации Ритма из AUTH_PLAN.md сохранён.

## Применение

`preview_sync_incoming` / `apply_sync_incoming` читают состояние согласованно;
apply пересчитывает решение под BEGIN IMMEDIATE. Обычные задачи, current regular,
history occurrence, rollover, stop/promotion/detach, категории, общая настройка
календаря, standalone/linked blocks и их отметки обрабатываются атомарно с
APPLIED baseline, полученным cache, резервированием UUID и журналом сада.
Ни исходящие факты, ни очередь не создаются из обычного incoming write.

Pending/frozen-unacked/rejected queue, regular/block facts и dirty input не
перезаписываются даже при равенстве дерева; конфликт сохраняет весь batch.
Отсутствие/retention не удаляет локальную историю. Пропущенный старый current
остаётся физически скрытым; completed history остаётся с датой/UUID. Закрытие
правила само по себе не удаляет дерево. Облачное удаление root/history и prune
используют общий archive owner: локальные файлы/фокус/корзина сохраняются.
Категории, нужные скрытой истории или корзине, сохраняются локально.

Calendar deletion сохраняет строку и durable archive source root/block.
Local task restore возвращает только source=root, а remote task restore не
снимает отдельно block marker; live block с новым поколением возвращается
явно. Повтор одной отметки не меняет причину. Archive caption без local root
сохраняется отдельно от дерева; календарь показывает подпись в сетке/шкале,
без drag/resize/edit или фиктивной задачи. Поздний live parent снова связывается
с прежним блоком. Read-only source/projection не считает placeholder удалением.

Монотонные версии/epoch и digest последнего live body остаются известными даже
после отсутствия сущности в очередном полном снимке. Нельзя вернуть старую
версию, противоречащую ту же ревизию или live после marker без нового epoch.
Совпадающий last-live digest разрешает дальнейший приём для сохранённой истории,
не превращая обычное равенство облака в доказательство отправки local pending.
UUID чужой ветки/владельца и перенос occurrence на иной root остаются конфликтом.

## Первоначальное объединение

`InitialMergeService.review` создаёт и проверяет local backup между двумя
согласованными предпросмотрами. Если профиль менялся во время backup, review
недействителен. `apply` проверяет копию и привязанный к профилю/очереди/снимку/
dirty-input token; TaskStore повторно проверяет token под write lock.
Сам `bootstrap=True` — внутренний API, а не подтверждение пользователя.
Runtime обязан использовать review/backup flow и получить выбор пользователя.

Для допустимого content conflict доступны local/remote решения. Local choice
сохраняет дерево и создаёт явную исходящую операцию/типизированный переход;
зависимость category restore идёт перед задачей. Это действие пользователя,
не incoming echo. Remote choice применяет выбранный вариант с теми же правилами
архива/epoch/owner. Изменившийся preview, pending или чужие UUID не обходятся
выбором. Необратимый в v1 возврат прежней роли истории не угадывается: недопустимый
выбор отклоняется, конфликт/данные сохраняются, remote вариант остаётся доступен.
Реальный диалог и получение согласия — следующий runtime/UI блок.

## Награды

Tasks-side permanent completion_claims фиксирует root/first-level IDs; исходящий
manual completion также отмечается, промежуточный incoming prune не создаёт
ложный claim. Первое объединение и восстановленная старая история только сеют
claims. Новое выполнение известной задачи создаёт remote_completion source event
одной транзакцией с деревом и baseline. Event доставляется существующим garden
cursor и платёжным/achievement ledger; повтор/restart/reopen не платит снова.
Для впервые увиденного уже выполненного корня completed_at должен быть позже
начала принятой синхронизации. Старое/неизвестное время — импорт истории, не
доказательство нового выполнения; данные импортируются без задних наград.
Фокус/время других устройств не выдумываются и не синхронизируются этим блоком.

## Tasks schema v25 и копии

- completion_claims (+ root index) и calendar_orphans — локальные данные,
  сохраняются в backup; ни текста удалённой задачи, ни файлов в claims нет.
- sync_inbound_versions (включая last-live digest), sync_inbound_clock и
  sync_capture_bases — binding metadata, удаляется только в staged backup.
- Migration v24 сохраняет дерево/архив и сеет старые claims из live/trash,
  переносит известный APPLIED baseline в version evidence. Cache не объявляется
  применённым. Старые поддерживаемые backup до v24 продолжают проверяться.
- Новое local intent, созданное после принятого foreign epoch, получает capture
  proof. Старый frozen BLOB не меняется и не перебазируется. Старые pending факты
  блокируют incoming advance. Даже первый head без собственного predecessor не
  получает foreign epoch из merely received cache: capture proof проверяется
  до freeze. Prepare не выдаёт старые факты за более новую правку.

## Доказательства

tests/test_sync_inbound_lifecycle.py: 46 новых lifecycle сценариев; focused с source/store/trash/outbox/prepare 125 passed (15,20 с),
/tmp/ritm-third-provenance-final.log. Приёмка включает root/current/history/retention,
calendar deletion/restart/restore/omitted tombstone, rollback на claims/archive/
baseline/recurrence/orphan/version SQL, dirty input, local/remote choice,
backup race/damage, v24 migration/staged sanitization, capture-base после foreign
epoch, phantom prune, timestamp/late old history и однократные награды.

Итог expanded: 1122 passed/11 deselected (110,84 с),
/tmp/ritm-third-final-verified.log. GUI Linux offscreen 5 passed (39,21 с),
/tmp/ritm-third-gui-final.log; Ruff check/format 19 Python, qmllint двух
изменённых QML и git diff --check passed.
Native X11 попытка: 3 failed (2,97 с), среда не подключается к display :0;
это не успешная native-проверка. Windows/ручная приёмка/весь pytest не выполнялись.
Только temporary fake profiles; без сервера/аккаунтов/личных данных/платных API.

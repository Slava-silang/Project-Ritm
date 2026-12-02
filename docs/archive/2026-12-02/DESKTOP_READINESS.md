> Архив на 2 декабря 2026. Историческая запись, не текущая инструкция.
> Актуальная навигация: [документация](../../README.md).

# Готовность автономного desktop-выпуска — 29 ноября 2026

Вердикт: оснований переходить к T31 как к приёмке готовой поставки пока нет.
T31 остаётся todo: его зависимости T30 и T30a не завершены. Это не требование
сначала реализовать облако. T41/T42, сервер и Mini App не блокируют автономный
выпуск; Claude, бабочки и необязательные API-ключи тоже не добавляются в него
автоматически. Основные desktop-функции отмечены done, однако готовность
исходников не равна готовности самостоятельного пакета.

## Фактическая проверка поставки

| Проверка | Результат | Значение |
| --- | --- | --- |
| Актуальный wheel | Собран в /tmp/ritm-readiness-wheel, версия 0.1.0, 41 288 029 байт | Python-пакет собирается; это не standalone |
| Состав wheel | 517 записей, 34 QML, update controller и companion_animation присутствуют | Последние исходники входят в Python-поставку |
| Графика | 101 запись сада, 80 dragon / 52 kitten / 118 dog записей с manifest | Новые runtime-ресурсы включены |
| Проверка имён в wheel | 0 найденных путей tests/server/backend/profiles/sources/review/mockups/design-v1/generated_images и DB/PEM/KEY | Это проверка состава, не аудит содержимого/секретов/лицензий |
| Qt-проверка установленного wheel вне checkout | 98 игровых PNG и проекция 100 клеток passed | Есть данные и корректное чтение садовой графики |
| Существующая standalone-папка dist/ritm-linux-x86_64 | Только один application QML (Main.qml), 155 строк против 3138 в исходниках; garden/три PNG-компаньона в runtime asset paths отсутствуют | Артефакт раннего T02 не представляет текущее приложение |
| pysidedeploy.spec | Явно перечислены 7 QML против 34 текущих | Конфигурация и итоговый standalone требуют T30; wheel force-include этого не заменяет |
| Установка N→N+1 / чистый Linux без Python и Qt | Для нынешней программы не проверена | T30/T30a не закрыты |
| Обновления GitHub | T30b1 готов: предложение открыть выпуск/позже/skip | Автоматической загрузки/подписанной установки пока нет; она остаётся T30b после первого выпуска |

Первый offline build остановился: hatchling отсутствовал в выбранном /tmp cache.
После разрешённой загрузки объявленной build dependency wheel собран успешно.
Это ограничение окружения, не дефект приложения. Зависимости runtime/lock,
Python-окружение пользователя и системные настройки не изменялись.

## Проверки исходников

- Первый полный pytest: 1789 passed / 27 failed (992,29 с), 1816 cases.
  Это НЕ зелёный единый прогон. 20 failures относятся к AF_INET callback/HTTP
  ограничениям среды (9 ChatGPT, 9 Ollama, 1 Gmail, 1 media). Ещё 7 — старые
  GUI-навигация/ширина и некорректная synthetic v5 fixture.
- Разобраны все 27 исходных failures. Разрешённые localhost повторы ниже плюс
  media callback 1 passed (0,54 с). После актуализации тестового helper и сценариев
  garden archive/export/month/Pomodoro: 41 passed (134,68 с), включая новый
  wide archive case. Weekly statistics: 4 passed (6,08 с); synthetic v5 удаляет
  только более поздние таблицы через migration_support, production migration
  не ослаблена. Всё проверено по совокупности, повторного полного прогона после
  правок test harness не было. Текущая коллекция добавляет один wide case.
- Ruff src/tests/scripts passed; qmllint всех 34 QML passed (пустой log).
- Обычная ограниченная среда запрещает AF_INET socket: ChatGPT callback-тесты
  получают PermissionError до настоящей логики OAuth. Повтор всего test_chatgpt
  с разрешённым localhost: 24 passed (10,24 с), без реальных аккаунтов/моделей.
- Подменный Ollama HTTP: 9 passed (4,63 с); реальный loopback Gmail callback
  на синтетических данных: 1 passed (0,20 с) с разрешённым localhost.
- Реальная авторизация, native X11/Wayland, Windows, безопасность/лицензии,
  performance baseline и реальная установка этим обзором не подтверждены.
  R02–R04/RELEASE_CHECKS остаются открытой выпускной работой.

Логи: /tmp/ritm-desktop-readiness-full.log, /tmp/ritm-readiness-collected.log,
/tmp/ritm-readiness-ruff.log, /tmp/ritm-readiness-qml.log,
/tmp/ritm-readiness-wheel-online.log, /tmp/ritm-readiness-wheel-qt.log,
/tmp/ritm-readiness-auth-permitted.log, /tmp/ritm-readiness-ollama-permitted.log,
/tmp/ritm-readiness-google-permitted.log, /tmp/ritm-readiness-media-permitted.log,
/tmp/ritm-readiness-ui-verified.log, /tmp/ritm-readiness-statistics-recheck.log.

Проверялось HEAD 13b9809 + существующие незакоммиченные изменения T29a–T29c
и их ресурсы. Не объявлять это проверкой чистого опубликованного коммита.
Исходники приложения/анимации не исправлялись: fingerprint 152 source/config
файлов остался e9d3347d8a4a8707022a8ae500b4036b8d0ac11cfef1c3d10ae4f9ec031b1a8b.
Актуализированы только тесты: gui_support выбирает реальное compact меню и
открывает lazy drawer мышью, dismiss перед header actions; archive scenario
проверяет narrow/wide, export ждёт закрытия SaveFile, Pomodoro учитывает sidebar,
v5 fixture удаляет поздние таблицы. Никаких прямых controller-вызовов вместо
пользовательской навигации или удаления assertions не добавлено.
Пользовательские данные не читались/не пересылались. Сборка wheel/артефакты
проверки — только /tmp.

## Следующий порядок

1. Сохранить готовую параллельную работу над компаньонами отдельным шагом,
   не включать её молча в документационный коммит этой проверки.
2. Выполнить T30: актуальный явный состав standalone, runtime ресурсы/плагины,
   исключение development/server/profile и проверка на чистом Linux.
3. Выполнить T30a: пакет поверх предыдущего, сохранение профиля, backup до
   миграции, прерывание/ошибки/отказ несовместимого старого клиента.
4. После готового пакета — T31 (итоговая приёмка/данные/авторизация/лицензии/
   замеры/инструкции). T32 — отдельно Windows; отсутствие Windows допускает
   только явно ограниченный Linux-выпуск.

Публикация, выбор лицензии, сокращение требований и закрытие T30/T30a/T31
этой проверкой не выполнялись. Автоустановщик не требуется для первого выпуска
в обход уже согласованного порядка T30a → T31 → T30b.

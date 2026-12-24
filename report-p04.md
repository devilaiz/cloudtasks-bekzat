## Отчёт по практике №8

- Учебный псевдоним: bekzat
- Ссылка на репозиторий: https://github.com/devilaiz/cloudtasks-bekzat
- Дата проверки: 24.12.2026
- Версия приложения: 0.2.0

## Таблица десяти обязательных проверок

| № | Запрос | HTTP-код | Фактический ответ (тело / сообщение) | Вывод |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `GET /lab/message` | 200 | `{"method":"GET","text":"hello"}` | Без query-параметра используется значение по умолчанию `"hello"`. |
| 2 | `GET /lab/message?text=bekzat` | 200 | `{"method":"GET","text":"bekzat"}` | Переданный query-параметр вернулся в JSON. |
| 3 | `GET /lab/message` (`--data-urlencode 'text=hello world'`) | 200 | `{"method":"GET","text":"hello world"}` | Кодирование URL корректно передало пробел. |
| 4 | `GET /lab/messages/7` | 200 | `{"method":"GET","message_id":7}` | Параметр пути принят как число `int` и вернулся числом. |
| 5 | `POST /lab/message` (`{"text":"hello"}`) | 200 | `{"method":"POST","text":"hello","saved":false}` | JSON-тело обработано; `saved=false` означает отсутствие сохранения. |
| 6 | `PUT /lab/message` (`{"text":"updated"}`) | 200 | `{"method":"PUT","text":"updated","saved":false}` | Обработчик вернул текст, но последующий GET снова даёт `"hello"`. |
| 7 | `DELETE /lab/message` | 200 | `{"method":"DELETE","deleted":false}` | Данные не удаляются, так как хранилища пока нет. |
| 8 | `GET /missing` | 404 | `{"detail":"Not Found"}` | Сервер работает, но такого маршрута не существует. |
| 9 | `POST /health` | 405 | `{"detail":"Method Not Allowed"}` (в заголовке `Allow: GET`) | Путь есть, но метод `POST` для него не разрешён. |
| 10 | `GET /lab/messages/abc` | 422 | JSON с `detail` (ошибка преобразования `message_id` в `int`) | Значение пути не является целым числом. |
| 11 | `POST /lab/message` (`{}`) | 422 | JSON с `detail` (отсутствует обязательное поле `text` в теле) | Данные не прошли проверку модели `MessageIn`. |
| 12 | `GET /health` при остановленном сервере | ответ не получен | `curl: (7) Failed to connect to 127.0.0.1 port 8000` | Это не 404: соединение не установлено, сервер выключен. После запуска снова отвечает `200`. |

## Разница между параметром пути и query-параметром
- **Параметр пути** (`/lab/messages/7`) — часть самого URL-адреса маршрута, обычно используется для идентификатора.
- **Строка запроса (query)** (`?text=bekzat`) — дополнительные параметры после `?`, передаются для фильтрации или опций.

## Повторная проверка прежних маршрутов
После добавления `http_lab.py` и перезапуска сервера старые маршруты работают без изменений (везде код `200`):
- `GET /`: `{"service":"CloudTasks","version":"0.2.0"}`
- `GET /health`: `{"status":"ok"}`
- `GET /about`: `{"service":"CloudTasks","purpose":"Учебный сервис управления задачами","stage":"Первое серверное приложение"}`
- `GET /info`: `{"project":"CloudTasks","author":"bekzat","lesson":4}`

## Подтверждения
- Успешный `POST /lab/message` в `/docs` (код 200): `screenshots/lab-post-200.png`
- Ошибка `422` в `/docs` с полем `detail`: `screenshots/lab-422.png`
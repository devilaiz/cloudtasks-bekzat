cat << 'EOF' > report-p08.md
# Отчёт по практике 16 — Подключение FastAPI-приложения к базе данных CloudTasks

## 1. Среда и миграции
- Версия API: `0.3.0` (`app/main.py`, `/docs`).
- Ветвь Git: `feature/module03-db-api`.
- СУБД: PostgreSQL 16 (`cloudtasks`), SQLAlchemy ORM + драйвер `psycopg`.
- Сверка схемы: `python -m scripts.verify_stage14` — `PASS: users/tasks соответствуют схеме занятия 14; данные не изменены`.
- Alembic: `stamp 001_stage14`, `upgrade head`, `current` — `001_stage14 (head)`, `check` — `No new upgrade operations detected.`.

## 2. Проверка CRUD и состояние таблицы `tasks`
Проверка выполнена через Swagger (`/docs`) и подтверждена запросом в `psql`:
- `id = 1` — `Подключить PostgreSQL (обновлено)`, `status = 'in_progress'`, `priority = 'normal'`, `due_date = NULL`, `owner_id = 1`, `created_at = 2026-12-29 11:06:34.000403+00`, `updated_at = 2026-12-29 11:38:16.093375+00` (подтверждён полный `PUT`: `created_at` и `owner_id` сохранены, `updated_at` обновлён, `priority` сброшен в `normal`).
- `id = 2` — `Проверить связь таблиц`, `status = 'in_progress'`, `priority = 'high'`, `due_date = NULL`, `owner_id = 1`, `created_at = 2026-12-29 11:06:34.000403+00`, `updated_at = 2026-12-29 11:06:34.000403+00` (исходная строка занятия 14 сохранена).
- `id = 10` — `Подключить PostgreSQL`, `status = 'new'`, `priority = 'high'`, `due_date = 2026-12-01`, `owner_id = 1`, `created_at = 2026-12-29 11:37:26.902203+00`, `updated_at = 2026-12-29 11:37:26.902203+00` (создана через `POST /tasks` с обрезкой крайних пробелов).

Негативные и граничные проверки:
- `GET /tasks/999999` → `404 Not Found`.
- `DELETE` временной задачи → `204 No Content` (пустое тело), повторный `GET` → `404`.
- Некорректные `POST` (пробелы в `title`, `status='closed'`, `priority='urgent'`, `due_date='not-a-date'`, лишнее поле `owner_id`, а также самостоятельный опыт с лишним `id` / `created_at`) → `422 Unprocessable Entity`, число строк в `tasks` не изменилось.

## 3. Проверка сохранности после перезапуска
- После остановки (`Ctrl+C`) и повторного запуска `uvicorn` запрос `GET /tasks/1` вернул те же поля, включая `updated_at`.
- После `docker compose -f compose.lab.yml restart db` и проверки `pg_isready` данные в PostgreSQL и ответ API совпали с состоянием до перезапуска.

## 4. Теоретические ответы
- **Почему полный `PUT` только с `title` сбрасывает остальные поля, но не меняет владельца:** `TaskInput` описывает полное состояние редактируемых полей задачи, поэтому отсутствующие поля получают значения по умолчанию (`status='new'`, `priority='normal'`, `description=''`, `due_date=null`). Поле `owner_id` отсутствует в `TaskInput` и сервером при `PUT` не перезаписывается.
- **Различие между `422`, `404` и `409`:** `422` возникает в Pydantic до обращения к БД при неверном типе, значении или лишних полях запроса; `404` — при корректном `id`, которого нет в БД; `409` — при нарушении ограничений целостности PostgreSQL (`IntegrityError`) с обязательным `rollback`.
- **Почему `FOREIGN KEY` не ограничивает доступ к чужой задаче:** внешний ключ проверяет только существование `owner_id` в таблице `users`, но не проверяет права текущего пользователя на чтение, изменение или удаление записи (это задача авторизации).

## 5. Скриншоты
- `screenshots/db-api-crud.png` — проверка миграции и операций CRUD (`SELECT` в PostgreSQL).
- `screenshots/db-api-persistence.png` — совпадение ответа `GET /tasks/1` до и после перезапуска API и БД.
EOF
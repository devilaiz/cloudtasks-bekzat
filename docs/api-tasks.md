cat << 'EOF' > docs/api-tasks.md
# API задач CloudTasks (`/tasks`, версия `0.3.0`)

## Хранение данных
Задачи хранятся постоянно в PostgreSQL (`users` и `tasks`) через SQLAlchemy ORM и драйвер `psycopg`. Структура БД управляется Alembic (baseline `001_stage14`).

На текущем лабораторном этапе аутентификация ещё не подключена: все задачи доступны без входа, а владельца при `POST` назначает сервер (демо-профиль `student01@example.invalid`).

## Модель запроса (`TaskInput`)
- `title` (`str`, 1–120 символов, обязательное; крайние пробелы обрезаются)
- `description` (`str`, до 2000 символов, по умолчанию `""`)
- `status` (`"new" | "in_progress" | "done"`, по умолчанию `"new"`)
- `priority` (`"low" | "normal" | "high"`, по умолчанию `"normal"`)
- `due_date` (`date | null`, по умолчанию `null`)

Лишние поля (`extra="forbid"`), включая `id`, `owner_id`, `created_at` и `updated_at`, запрещены и возвращают `422`.

## Модель ответа (`TaskOut`)
Включает все поля `TaskInput` и серверные поля:
- `id` (`int > 0`) — генерируется PostgreSQL (`Identity`)
- `owner_id` (`int > 0`) — внешний ключ на `users.id`
- `created_at` (`datetime`, UTC)
- `updated_at` (`datetime`, UTC)

## Маршруты
- `GET /tasks` — список задач (сортировка по `id`), поддерживается фильтр `?status=new|in_progress|done` (`200`)
- `POST /tasks` — создание задачи (`201`)
- `GET /tasks/{task_id}` — получение задачи по `id > 0` (`200`, `404`)
- `PUT /tasks/{task_id}` — **полная замена** редактируемых полей (`200`, `404`): пропущенные необязательные поля сбрасываются к значениям по умолчанию (`description=""`, `status="new"`, `priority="normal"`, `due_date=null`), при этом `id`, `owner_id` и `created_at` сохраняются, а `updated_at` обновляется сервером
- `DELETE /tasks/{task_id}` — удаление задачи (`204` с пустым телом, `404`)

## Коды ошибок
- `422 Unprocessable Entity` — ошибка валидации входного JSON в Pydantic до обращения к БД
- `404 Not Found` — задача с переданным `task_id` не найдена в БД
- `409 Conflict` — нарушение ограничений целостности PostgreSQL (`IntegrityError`), выполняется `rollback`
- `503 Service Unavailable` — отсутствует демо-профиль владельца (`student01@example.invalid`), требуется запуск `python -m scripts.prepare_demo`
EOF
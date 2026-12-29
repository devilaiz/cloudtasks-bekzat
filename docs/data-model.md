# Модель данных CloudTasks (миграция `002_auth`)

## Таблица `users`
- `id` (`integer`, PK, Identity)
- `name` (`varchar`, обязательное)
- `email` (`varchar`, уникальное, нормализуется в нижний регистр)
- `role` (`varchar`: `"user"` или `"admin"`, по умолчанию `"user"`)
- `password_hash` (`varchar`, nullable — добавлен миграцией `002_auth`; для старых учебных записей остаётся `NULL` до локальной активации скриптом `scripts.activate_demo`)

## Таблица `tasks`
- `id` (`integer`, PK, Identity)
- `title` (`varchar(120)`, обязательное)
- `description` (`varchar(2000)`, по умолчанию `""`)
- `status` (`"new" | "in_progress" | "done"`)
- `priority` (`"low" | "normal" | "high"`)
- `due_date` (`date`, nullable)
- `owner_id` (`integer`, FK → `users.id`)
- `created_at` (`timestamptz`, UTC)
- `updated_at` (`timestamptz`, UTC)

## Миграции Alembic
- `001_stage14` — baseline-схема таблиц `users` и `tasks`.
- `002_auth` — добавление столбца `password_hash` в таблицу `users` без изменения существующих `id` и задач.

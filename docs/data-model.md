cat << 'EOF' > docs/data-model.md
# Модель данных CloudTasks

## Сущности и поля

### User (`users`)
- `id` (`INTEGER GENERATED ALWAYS AS IDENTITY`, PK) — уникальный идентификатор пользователя.
- `name` (`TEXT`, `NOT NULL`, `CHECK` длина 1–120 без пробелов по краям) — отображаемое имя.
- `email` (`TEXT`, `NOT NULL`, `UNIQUE`, `CHECK` нижний регистр без пробелов и есть `@`) — электронная почта.
- `role` (`TEXT`, `NOT NULL`, `DEFAULT 'user'`, `CHECK` `'user' | 'admin'`) — роль пользователя.
- `created_at` (`TIMESTAMPTZ`, `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP`) — дата и время создания.

### Task (`tasks`)
- `id` (`INTEGER GENERATED ALWAYS AS IDENTITY`, PK) — уникальный идентификатор задачи.
- `title` (`TEXT`, `NOT NULL`, `CHECK` длина 1–120 и без пробелов по краям) — название задачи.
- `description` (`TEXT`, `NOT NULL`, `DEFAULT ''`, `CHECK` длина ≤ 2000) — описание.
- `status` (`TEXT`, `NOT NULL`, `DEFAULT 'new'`, `CHECK` `'new' | 'in_progress' | 'done'`) — статус.
- `priority` (`TEXT`, `NOT NULL`, `DEFAULT 'normal'`, `CHECK` `'low' | 'normal' | 'high'`) — приоритет.
- `due_date` (`DATE`, nullable) — срок выполнения.
- `owner_id` (`INTEGER`, `NOT NULL`, FK → `users(id) ON DELETE RESTRICT`) — владелец задачи.
- `created_at` (`TIMESTAMPTZ`, `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP`) — дата создания.
- `updated_at` (`TIMESTAMPTZ`, `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP`) — дата обновления.

## Связь и ограничения
- **Один ко многим (`1:N`):** один пользователь (`users`) может владеть множеством задач (`tasks`), у каждой задачи ровно один владелец (`owner_id`).
- **Удаление владельца запрещено (`ON DELETE RESTRICT`):** нельзя удалить пользователя, пока у него есть хотя бы одна задача.
- **Почему `email` уникален, а `title` — нет:** `email` служит для однозначной идентификации профиля, дубликат недопустим. Одинаковые названия задач (например, «Сдать отчёт») могут встречаться у разных пользователей или повторяться у одного и того же.
- **Про аутентификацию:** поле `password_hash` будет добавлено на этапе реализации входа; сейчас таблица `users` хранит только профили владельцев задач.
EOF
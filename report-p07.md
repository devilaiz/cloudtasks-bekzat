cat << 'EOF' > report-p07.md
# Отчёт по практике 14 — Проектирование базы данных CloudTasks

## 1. Среда и структура БД
- СУБД: PostgreSQL 16 (служба `db` из `compose.lab.yml`).
- База данных и служебный пользователь СУБД: `cloudtasks`.
- Ветвь Git: `feature/module03-schema`.
- Файлы: `docs/data-model.md`, `db/01-schema.sql`, `db/02-demo.sql`, `db/03-checks.sql`, `db/04-own-check.sql`.

## 2. Учебные данные (`db/02-demo.sql`)
- `users`: 1 профиль (`id = 1`, `student01@example.invalid`, роль `user`).
- `tasks`:
  - `id = 1` — `Спроектировать базу CloudTasks` (`status = 'new'`, `priority = 'normal'`).
  - `id = 2` — `Проверить связь таблиц` (`status = 'in_progress'`, `priority = 'high'`).

## 3. Проверка отказов (`db/03-checks.sql`)
Все 5 проверок вернули `PASS`, исходные строки сохранены:
1. Повтор `email` (`UNIQUE`) — запрещён.
2. Неизвестный `owner_id` (`FOREIGN KEY`) — запрещён.
3. Неверный `status` (`CHECK`) — запрещён.
4. Пустое название (`CHECK`) — запрещено.
5. Удаление владельца с задачами (`ON DELETE RESTRICT`) — запрещено.

## 4. Самостоятельная проверка (`db/04-own-check.sql`)
- Вставка `priority = 'urgent'` отклонена с откатом транзакции (`ROLLBACK`).
- Ошибка: `new row for relation "tasks" violates check constraint "tasks_priority_check"`.
- Причина: допустимы только `'low'`, `'normal'`, `'high'`.

## 5. Запрос задач `in_progress` с email владельца
SELECT t.id, t.title, t.status, t.priority, u.email AS owner FROM tasks AS t JOIN users AS u ON u.id = t.owner_id WHERE t.status = 'in_progress' ORDER BY t.id;

Результат: 1 строка — `id = 2`, `Проверить связь таблиц`, `in_progress`, `high`, `student01@example.invalid`.

## 6. Теоретические ответы
- `FOREIGN KEY` не заменяет авторизацию: он проверяет только существование `owner_id` в `users`, но не права доступа текущего клиента к чужим задачам.
- `updated_at` не обновляется через `DEFAULT`: `DEFAULT CURRENT_TIMESTAMP` срабатывает только при `INSERT`, при `UPDATE` время нужно менять явно в запросе, триггером или через ORM.

## 7. Скриншоты
- `db-schema.png` — вывод `\dt`, `\d users`, `\d tasks`.
- `db-checks.png` — вывод `JOIN`, 5 `PASS` и проверка сохранности после перезапуска `db`.
EOF
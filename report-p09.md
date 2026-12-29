# Отчёт по практике 18 — Реализация аутентификации и ролевого доступа в CloudTasks

## 1. Среда и миграции
- Версия API: `0.3.1` (`app/main.py`, `/docs`).
- Ветвь Git: `feature/module03-auth`.
- СУБД: PostgreSQL 16 (`cloudtasks`), Alembic `001_stage14` → `002_auth`.
- Миграция `002_auth` добавила столбец `password_hash` в таблицу `users` без потери старых `id` и задач (`1`, `2`, `10`).

## 2. Реализация защиты
- Подключены `app/core/security.py`, `app/schemas/auth.py`, `app/api/dependencies.py`, `app/api/auth.py`, `app/api/admin.py`, `app/api/validation_errors.py`.
- В `app/services/tasks.py` удалена привязка к `DEMO_EMAIL`, добавлена проверка `ensure_task_access(task, user)` (`403` для чужих задач у роли `user`).
- В `app/api/tasks.py` все 5 CRUD-маршрутов защищены зависимостью `CurrentUser`; `owner_id` задаётся сервером при создании и не изменяется при `PUT`.

## 3. Проверка сценариев
- Анонимный `GET /tasks` → `401 Unauthorized`.
- Регистрация `student.a@example.invalid` и `student.b@example.invalid` → `201 Created` (`role: "user"`, без пароля и хеша в ответе).
- Повторный `email` → `409 Conflict`; передача `role: "admin"` при регистрации или `owner_id` при `POST /tasks` → `422 Unprocessable Entity`; короткий пароль → `422` без отражения введённого пароля.
- Вход с неверным паролем → общий `401 Unauthorized`; с верным → `200 OK` (`Bearer`).
- Изоляция двух пользователей: пользователь Б не видит задачи А в `GET /tasks`, получает `403` при `GET`/`PUT`/`DELETE` задачи А и `403` на `GET /admin/users`; данные А в PostgreSQL не изменяются.
- Активация прежнего профиля выполнена через `python -m scripts.activate_demo`, назначение администратора Б — через `python -m scripts.promote_admin`. После назначения `admin` текущий токен Б получил доступ к `GET /admin/users` (`200`), общему списку задач и операциям над задачами А с сохранением прежнего `owner_id` при `PUT`.

## 4. Сохранность данных и самостоятельный опыт
- После перезапуска FastAPI с тем же `AUTH_SECRET` и перезапуска контейнера PostgreSQL (`restart db`) контрольные задачи и профили сохранились.
- **Почему один `FOREIGN KEY` не защитил бы от удаления чужой задачи:** внешний ключ `tasks.owner_id -> users.id` проверяет только ссылочную целостность (существование владельца в таблице `users`). Проверку прав на операцию выполняет прикладная авторизация (`ensure_task_access` в `app/services/tasks.py`), возвращающая `403 Forbidden` до обращения к `db.delete` / `db.commit`.

## 5. Скриншоты
- `screenshots/auth-roles.png` — версия миграции `002_auth`, роли в `users` и ответ `/auth/me` или `/admin/users` (без паролей, токенов и хешей).
- `screenshots/task-access.png` — отказы `403` на чужую задачу, разрешённая операция и сохранность контрольной задачи.
EOF
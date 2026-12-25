## Отчёт по практике №12

- Учебный псевдоним: bekzat
- Ссылка на репозиторий: https://github.com/devilaiz/cloudtasks-bekzat
- Дата проверки: 25.12.2026
- Базовая ветвь: main
- Тематическая ветвь: docs/module02-api

## Ветвление и коммиты
- Исходный коммит плана (`docs/module02-plan.md`, `.gitignore`): `<ХЕШ_ПЛАНА>`
- Коммит в тематической ветви (`docs/api-review.md`): `<ХЕШ_API_REVIEW>`
- Независимый коммит в базовой ветви (переход к PostgreSQL): `<ХЕШ_БАЗЫ>`
- Коммит слияния (`merge --no-ff`): `<ХЕШ_MERGE>` (два родителя: `<ХЕШ_БАЗЫ>` и `<ХЕШ_API_REVIEW>`)

Оба изменения сохранились после слияния, потому что они были выполнены в разных файлах (`docs/api-review.md` и `docs/module02-plan.md`) и Git объединил обе линии истории в merge-коммите.

## Проверка API после слияния
- `GET /health` → `200`, `{"status":"ok"}`
- `GET /info` → `200`, `{"project":"CloudTasks","author":"bekzat","lesson":4}`
- `GET /lab/message` → `200`, `{"method":"GET","text":"hello"}`
- `GET /tasks` (исходный) → `200`, `[]`
- `POST /tasks` (`Verify module 2`) → `201`, создан `id: 1`
- `GET /tasks/1` → `200`
- `PUT /tasks/1` (`status=done`, `description="Merge checked"`) → `200`, `id: 1` сохранён
- `GET /tasks?status=done` → `200`, задача присутствует
- `DELETE /tasks/1` → `204`, пустое тело
- `GET /tasks/1` после удаления → `404`, `{"detail":"Task not found"}`

## Границы хранения
Git сохраняет только исходный код, документацию и историю изменений, но не словарь `tasks` в оперативной памяти процесса. Поэтому при перезапуске Uvicorn задачи пропадают; для постоянного хранения в следующем модуле будет подключён PostgreSQL.

## Подтверждения
- Граф истории Git и коммит слияния: `screenshots/git-history.png`
- Базовая ветвь на GitHub с финальным коммитом и документами: `screenshots/github-module02.png`
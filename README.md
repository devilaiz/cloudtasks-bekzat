# CloudTasks начальный проект

Это готовый проверочный сервер занятия №2. Создание собственного сервера предусмотрено занятием №4. Запускать команды из корня проекта.

```bash
python -m pip install -r requirements-lock.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

В другом терминале: `curl http://127.0.0.1:8000/health`. Ожидается `{"status":"ok"}`. В Codespaces открыть порт 8000 через панель Ports; проверить `/`, `/health`, `/docs`. URL Codespaces не является постоянным production-развёртыванием.

Преподаватель: опубликовать этот каталог как шаблонный репозиторий, выполнить облачную приёмку из спецификации. Файл compose.lab.yml предназначен только для пробы PostgreSQL; переменная LAB_DB_PASSWORD должна быть задана до запуска. Не хранить пароль в репозитории.

## Текущая структура проекта
- `app/main.py` — точка входа: создаёт объект `app = FastAPI(...)` и подключает роутер.
- `app/api/routes.py` — маршруты и обработчики (`/`, `/health`, `/about`, `/info`).
- `docs/architecture.md` — архитектурная записка и план развития проекта.
- `docs/architecture.svg` — схема текущих и планируемых компонентов.

## Команда запуска
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

## HTTP-лаборатория (`app/api/http_lab.py`)
Модуль добавляет учебную группу маршрутов с префиксом `/lab` для проверки методов `GET`, `POST`, `PUT`, `DELETE`, параметров пути и строки запроса, а также валидации JSON-тела. Данные не сохраняются.

Запуск сервера:
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

curl -i '[http://127.0.0.1:8000/lab/message?text=bekzat](http://127.0.0.1:8000/lab/message?text=bekzat)'
curl -i -X POST [http://127.0.0.1:8000/lab/message](http://127.0.0.1:8000/lab/message) -H 'Content-Type: application/json' --data '{"text":"hello"}'

## API задач (`app/api/tasks.py` и `app/schemas/task.py`)
Реализован CRUD для `/tasks` (создание, список с фильтром `status`, чтение по `id`, полная замена `PUT`, удаление `DELETE`) с валидацией через Pydantic (`TaskInput` / `TaskOut`). Подробный контракт описан в `docs/api-tasks.md`.

Ограничение: задачи хранятся только в памяти одного процесса и очищаются при перезапуске Uvicorn.

## Состояние проекта (модуль 2 завершён)
- Работают маршруты `/`, `/health`, `/about`, `/info`, HTTP-лаборатория `/lab` и REST API задач `/tasks`.
- Данные задач пока хранятся в оперативной памяти процесса и очищаются при перезапуске.
- Следующий этап — подключение PostgreSQL для постоянного хранения.
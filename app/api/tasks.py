from typing import Annotated, Literal
from fastapi import APIRouter, Path, Response
from app.api.dependencies import DB, CurrentUser
from app.schemas.task import TaskInput, TaskOut
from app.services import tasks as service

router = APIRouter(prefix="/tasks", tags=["Tasks"])
not_found = {404: {"description": "Задача не найдена"}}


@router.get("", response_model=list[TaskOut])
def list_tasks(
    db: DB,
    user: CurrentUser,
    status: Literal["new", "in_progress", "done"] | None = None,
):
    return service.list_tasks(db, status, user)


@router.post("", response_model=TaskOut, status_code=201)
def create_task(payload: TaskInput, db: DB, user: CurrentUser):
    return service.create_task(db, payload, user)


@router.get("/{task_id}", response_model=TaskOut, responses=not_found)
def get_task(task_id: Annotated[int, Path(gt=0)], db: DB, user: CurrentUser):
    return service.find_task(db, task_id, user)


@router.put("/{task_id}", response_model=TaskOut, responses=not_found)
def update_task(
    task_id: Annotated[int, Path(gt=0)],
    payload: TaskInput,
    db: DB,
    user: CurrentUser,
):
    return service.replace_task(db, task_id, payload, user)


@router.delete("/{task_id}", status_code=204, responses=not_found)
def delete_task(task_id: Annotated[int, Path(gt=0)], db: DB, user: CurrentUser):
    service.delete_task(db, task_id, user)
    return Response(status_code=204)

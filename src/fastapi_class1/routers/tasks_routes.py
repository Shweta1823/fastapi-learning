from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi_class1.db import get_db
from fastapi_class1.models import Task ## Database model
from fastapi_class1.schemas import TaskCreate, TaskPatch, TaskRead ## Pydantic models

router = APIRouter(prefix="/tasks", tags=["Tasks API"]) # -> techicious.com/api/v1/tasks

@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)) -> Task:
    task = Task(**payload.model_dump()) # FORM FILLING -> TaskCreate (Pydantic model) to JSON (dict) to Task (SQLAlchemy model)
    db.add(task) ## -> SQL Query -> INSERT INTO tasks (title, description, priority, done) VALUES ("Hello I am Task Title", "Hello I am Task Description", "medium", 0);
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise ## -> Stops here and shows an error to the user
    db.refresh(task)
    return task

@router.get("", response_model=list[TaskRead])
def list_tasks( # -> GET /tasks?done=true&limit=20&offset=20
    done: bool | None = None,
    limit: int = Query(default=20, ge=1, le=100), ## -> Used for Pagination, limit the number of results returned by the API
    offset: int = Query(default=0, ge=0), ## -> Used for Pagination, skip the first 'offset' number of results
    db: Session = Depends(get_db),
) -> list[Task]:
    stmt = select(Task) # -> SQL Query -> SELECT * FROM tasks order by id asc limit <limit> offset <offset>;
    return list(db.scalars(stmt.order_by(Task.id.asc()).limit(limit).offset(offset)).all())

## UPDATE /tasks/{task_id} -> PATCH /tasks/{task_id}
@router.patch("/{task_id}", response_model=TaskRead)
def patch_task(task_id: int, payload: TaskPatch, db: Session = Depends(get_db)) -> Task:
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)) -> Response:
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
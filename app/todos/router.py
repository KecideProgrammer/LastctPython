from fastapi import APIRouter, Depends, HTTPException

from app.auth.service import get_current_user
from app.database import get_db
from app.tasks import send_notification
from app.todos import service
from app.todos.schemas import TodoCreate, TodoOut, TodoUpdate

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("", response_model=list[TodoOut])
def read_todos(db=Depends(get_db), user=Depends(get_current_user)):
    return service.get_user_todos(db, user)


@router.post("", response_model=TodoOut, status_code=201)
def add_todo(data: TodoCreate, db=Depends(get_db), user=Depends(get_current_user)):
    todo = service.create_todo(db, data, user)
    send_notification.delay(user.email, todo.title)
    return todo


@router.put("/{todo_id}", response_model=TodoOut)
def change_todo(
    todo_id: int, data: TodoUpdate, db=Depends(get_db), user=Depends(get_current_user)
):
    todo = service.get_todo(db, todo_id, user)
    if todo is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return service.update_todo(db, todo, data)


@router.delete("/{todo_id}", status_code=204)
def remove_todo(todo_id: int, db=Depends(get_db), user=Depends(get_current_user)):
    todo = service.get_todo(db, todo_id, user)
    if todo is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    service.delete_todo(db, todo)

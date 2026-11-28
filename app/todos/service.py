from app.todos.models import Todo


def get_user_todos(db, user):
    return db.query(Todo).filter(Todo.owner_id == user.id).all()


def get_todo(db, todo_id, user):
    return (
        db.query(Todo)
        .filter(Todo.id == todo_id, Todo.owner_id == user.id)
        .first()
    )


def create_todo(db, data, user):
    todo = Todo(title=data.title, description=data.description, owner_id=user.id)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def update_todo(db, todo, data):
    if data.title is not None:
        todo.title = data.title
    if data.description is not None:
        todo.description = data.description
    if data.done is not None:
        todo.done = data.done
    db.commit()
    db.refresh(todo)
    return todo


def delete_todo(db, todo):
    db.delete(todo)
    db.commit()

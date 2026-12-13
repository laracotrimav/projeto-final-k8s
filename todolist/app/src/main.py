from fastapi import FastAPI, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from src.database import SessionLocal
from src.models import Todo


app = FastAPI()

templates = Jinja2Templates(directory="templates")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    todos = db.query(Todo).all()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"todos": todos}
    )


@app.post("/add")
def add_todo(title: str = Form(...), db: Session = Depends(get_db)):
    todo = Todo(title=title)
    db.add(todo)
    db.commit()

    return RedirectResponse("/", status_code=303)


@app.post("/complete/{todo_id}")
def complete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if todo:
        todo.completed = not todo.completed
        db.commit()

    return RedirectResponse("/", status_code=303)


@app.post("/delete/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if todo:
        db.delete(todo)
        db.commit()

    return RedirectResponse("/", status_code=303)
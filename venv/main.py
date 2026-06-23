from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

todos=[]

class Todo(BaseModel):
    id: int
    title: str
    completed: bool

@app.post("/todos")
def create_todo(todo:Todo):
    todos.append(todo)
    return {"message": todo.title, "status":todo.completed}

@app.get("/todos")
def get_todos():
    return {"Todos": todos}

@app.get("/todos/{todo_id}")
def get_todo_by_id(todo_id:int):
    for todo in todos:
        if todo.id==todo_id:
            return {"message":"Todo found","Todo":todo}
    return {"message":"Error","Todo":"Not found"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,updated_todo:Todo):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updated_todo
            return {"message":"success","Data":todos[index]}
    return {"message":"invalid todo id"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            temp=todos.pop(index)
            return {"message":"success","Data":temp}
    return {"message":"Todo not found"}
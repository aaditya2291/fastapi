from fastapi import FastAPI, Body

app =FastAPI()

todo = [
    {
        "title":"Task1", "description":'My Task1', "completed":False
    },
    {
        "title":"Task2", "description":'My Task2', "completed":False
    },
    {
        "title":"Task3", "description":'My Task3', "completed":False
    }
]


@app.get("/hello")
def hello():
    return("Hello World")

@app.get("/todo/all")
def get_todos():
    return todo

@app.post("/todo_create")
def set_todo(new_todo=Body()):
    todo.append(new_todo)
    return("message:" "Success")
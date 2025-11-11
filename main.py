from fastapi import FastAPI,Body , Depends
from schemas import ItemBase


app = FastAPI()

fakeDatabase = {
    1: {"task": "Do the laundry"},
    2: {"task": "Clean the house"},
    3: {"task": "Buy groceries"},
    
}

@app.get("/{id}")
def getItemBy(id: int):
    return fakeDatabase[id]


# pydantic way
@app.post("/")
def addItem(item: ItemBase):
    new_id = len(fakeDatabase.keys()) + 1
    fakeDatabase[new_id] = {"task": item.task}
    return fakeDatabase


@app.put("/{id}")
def updateItem(id: int, item: ItemBase):
    fakeDatabase[id]["task"] = item.task
    return fakeDatabase

@app.delete("/{id}")
def deleteItem(id: int):
    del fakeDatabase[id]
    return fakeDatabase

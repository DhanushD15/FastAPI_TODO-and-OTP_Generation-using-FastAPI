from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy.orm import Session
from schemas import TodoResponse,TodoCreate, TodoUpdate
from Databases import Base, sessionlocal,engine
from models import Todo
from dependencies import get_db
from FileUpload import FileUpload
import Authentication.auth as auth

Base.metadata.create_all(bind=engine)
app=FastAPI()
app.include_router(FileUpload.router)
app.include_router(auth.router)


@app.post("/todoscreate",response_model=TodoResponse,tags=["TODO Creation"])
def create(todo: TodoCreate, db:Session=Depends(get_db)):
    db_todo=Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


@app.get("/todofetch",response_model=list[TodoResponse],tags=["FetchAll TODO"])
def fetchall(db:Session=Depends(get_db)):
    return db.query(Todo).all()

@app.get("/todofetch/{id}",response_model=TodoResponse,tags=["Fetch TODO"])
def fetch(id:int,db:Session=Depends(get_db)):
    data=db.query(Todo).filter(Todo.id==id).first()
    if not data:
        raise HTTPException(status_code=404,detail="Todo Data not found")
    return data

@app.put("/todoupdate/{id}", tags=["Updaate TODO"])
def update(id:int,updated:TodoCreate,db:Session=Depends(get_db)):
    data=db.query(Todo).filter(Todo.id==id).first()
    if not data:
        raise HTTPException(status_code=404,detail="Todo Data not found")
    for key,value in updated.dict().items():
        setattr(data, key, value)
    db.commit()
    db.refresh(data)
    return {"message":"Todo Deleted Successfully"}

@app.delete("/deletetodo/{id}",tags=["Delete TODO"])
def deletetodo(id:int,db:Session=Depends(get_db)):
    data=db.query(Todo).filter(Todo.id==id).first()
    if not data:
        raise HTTPException(status_code=404,detail="Not Found")
    db.delete(data)
    db.commit()
    return {"message":"Todo Deleted Successfully"}
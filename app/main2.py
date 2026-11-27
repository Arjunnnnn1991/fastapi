# kill -9 $(lsof -t -i :8000) uvicorn app.main2:app --reload
from datetime import datetime
from typing import List, Optional


from fastapi import Depends, FastAPI, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from . import models
from .database import engine, get_db ,SessionLocal

models.Base.metadata.create_all(bind=engine)

from .import schema

from .routers import post,user,auth
app = FastAPI()
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
@app.get("/")
def root():
    return {"message":"hellow"}
@app.get("/sqlalchemy")
def test_posts(db: Session=Depends(get_db)):
    return {"status=":"success"}
@app.get("/getall")
def gate(db:Session=Depends(get_db)):
    posts=db.query(models.Post).all()
    print("here u goo fmeeeee")
    return {"fmao daddyyyyy":posts}
@app.post("/new_post",status_code=status.HTTP_201_CREATED,response_model=schema.outputpost)
def create_new(new_post :schema.Post,db :Session=Depends(get_db)):
    npost=models.Post(**new_post.model_dump())
    db.add(npost)
    db.commit()
    db.refresh(npost)
    print(f"success &f{npost}")
    return {npost}
@app.put("/update_one")
def chnageme(id:int,post:schema.Post,db:Session=Depends(get_db)):
    new_pos=db.query(models.Post).filter(models.Post.id==id)
    new_posi=new_pos.first()
    if not new_posi:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with  id: {id} does not exist")
    else:
        new_pos.update(post.model_dump(),synchronize_session=False)
        db.commit()
        return {"data done my  hoe":new_pos.first()}


@app.delete("/del")
def fmao(idd:int,db:Session=Depends(get_db)):
    pos=db.query(models.Post).filter(models.Post.id==idd)
    if not pos.first():
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    else :
        pos.delete(synchronize_session=False)
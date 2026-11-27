from fastapi import APIRouter,Response,status,HTTPException,Depends
from ..database import engine, get_db ,SessionLocal
from .. import models
from ..import schema, oauth2
from sqlalchemy.orm import Session
from typing import List, Optional
router=APIRouter()



def root():
    return {"message":"hellow"}


@router.get("/sqlalchemy")
def test_posts(db: Session=Depends(get_db)):
    return {"status=":"success"}


@router.get("/getall",response_model=List[schema.outputpost])
def gate(db:Session=Depends(get_db)):
    posts=db.query(models.Post).all()
    print("here u goo fmeeeee")
    return posts


@router.post("/new_post",status_code=status.HTTP_201_CREATED,response_model=schema.outputpost)
def create_new(new_post :schema.Post,db :Session=Depends(get_db), user: int = Depends(oauth2.get_current_user)):
    npost=models.Post(owner_id=user.id,**new_post.model_dump())  #neeed key value pair for all the entitis as its a constructure
    db.add(npost)
    db.commit()
    db.refresh(npost)
    print("success\n")
    return npost


@router.put("/update_one")
def chnageme(id:int,post:schema.Post,db:Session=Depends(get_db)):
    new_pos=db.query(models.Post).filter(models.Post.id==id)
    new_posi=new_pos.first()
    if not new_posi:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with  id: {id} does not exist")
    else:
        new_pos.update(post.model_dump(),synchronize_session=False)
        db.commit()
        return {"data done my  hoe":new_pos.first()}


@router.delete("/del")
def fmao(idd:int,db:Session=Depends(get_db)):
    pos=db.query(models.Post).filter(models.Post.id==idd)
    if not pos.first():
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    else :
        pos.delete(synchronize_session=False)
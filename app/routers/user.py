from fastapi import APIRouter,Response,status,HTTPException,Depends
from ..database import  get_db 
from .. import models
from ..import schema
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..hashing import hash_password
from typing import List
router=APIRouter()



@router.get("/alluser",response_model=List[schema.outuser])
def showme(db:Session=Depends(get_db)):
    post=db.query(models.User).all()
    return post



@router.get("/id/{id}",response_model=schema.outuser)
def showw(id:int,db:Session=Depends(get_db)):
    ans=db.query(models.User).filter(models.User.id==id).first()
    if not ans:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user wwith id{id} not found fmao now ")
    return ans



@router.post("/create_user")
def newww(user:schema.create_user,db:Session=Depends(get_db)):
    npost=models.User(email=user.email,password=hash_password(user.password))
    db.add(npost)
    try:
         db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"email already exists")
    db.refresh(npost)
    return npost


@router.put("/update_user_full/{id}")
def doitt(id:int,updated_user:schema.create_user,db:Session=Depends(get_db)):
    t=db.query(models.User).filter(models.User.id==id)
    if not t.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    # t.update(updated_user.model_dump())
    t.update({
        "email":updated_user.email,
        "password":hash_password(updated_user.password)
    })
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT)
    return t.first()

@router.patch("/update_pass")
def doooooo():
    return {"hi":"by"}
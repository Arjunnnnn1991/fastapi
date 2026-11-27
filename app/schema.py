from pydantic import BaseModel,EmailStr
from typing import Optional
class outuser(BaseModel):
    email:str
    user_id:int
    class Config:
        orm_mode=True

class Post(BaseModel):
    title:str
    content:str
    published:bool =True
    rating:Optional[int]=None
class createpost(Post):
    pass
class outputpost(BaseModel):
    id:int
    title:str
    published:bool
    owner_id:int
    owner:outuser
    class Config:
        orm_mode=True
class create_user(BaseModel):
    email:EmailStr
    password:str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[int] = None
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
import psycopg
from psycopg.rows import dict_row
# uvicorn app.main:app --reload
# kill -9 $(lsof -t -i :8000)
# uvicorn app.main:app --reload
while True:
    try :
        conn = psycopg.connect(host='localhost', dbname='fast_api_db', user='postgres', password='Arjun99',row_factory=dict_row)
        print("success")
        cursor=conn.cursor()
        break
    except  Exception as er:
        print("connecion failed")
        print(er)
from typing import Optional
class Post(BaseModel):
    title: str
    content : str
    published :bool =True
    rating : Optional[int]=None
    
app=FastAPI()
i=1
posts=[{"id":5,"title":"oh yes daddy 1","content":"ohh yess my content","published":True,"rating":10}]
@app.get("/")
async def root():
    return {"meaasage": "arjun boiss huu mai"}
@app.get("/path")
def get_path():
    cursor.execute("""SELECT * FROM posts""")
    temp=cursor.fetchall()
    print(temp)
    return {"sup":temp}
@app.post("/posts")
# def cp(storebox : dict = Body(...)):
#     print (storebox)
#     return {"post":"success"}
def cp(storebox :Post):
    # print (storebox)
    # temp=storebox.dict()
    global i
    i+=1
    cursor.execute("""INSERT INTO  posts (TITLE,CONTENT,PUBLISHED,ID) VALUES(%s,%s,%s,%s)""",(storebox.title,storebox.content,storebox.published,i))
    conn.commit()
    return {"data saved as"} 
def get_me_min(id):
    for p in posts:
        if(p['id']==int(id)) :
            return p
@app.get("/posts/{idd}",status_code=status.HTTP_201_CREATED)
def get_one_post(idd:int,response: Response):
    cursor.execute("""select * from posts where id=%s""",(str(idd),))
    temp=cursor.fetchone()
    print(temp)
    return {"temp":temp}
   
#    temp= (get_me_min(id))
#    if not temp:
#     #    response.statuscode=status.HTTP_404_NOT_FOUND
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"details with id{id} not found ")
#    else:
#        return temp
def finder(id:int):
    for i,p in enumerate(posts):
        if p["id"]==id:
            return i
    return None
@app.delete("/post/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int):
    x=finder(id)
    if x is None:
         raise HTTPException(status_code=404, detail="Post not found")
    else :
        posts.pop(x)
        return Response(status_code=status.HTTP_204_NO_CONTENT)
@app.put("/post/{id}")
def update_me(id:int,tem:str):
   
   def update_me(id: int, post: Post):
    def update_me(id: int, post: Post):
        cursor.execute("""UPDATE posts SET title = %s WHERE id = %s RETURNING *""",
        (post.title, id),)
    updated = cursor.fetchone()
    conn.commit()
   
   
    return {"im done daddy"}
  
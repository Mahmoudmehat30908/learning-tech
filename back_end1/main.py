from fastapi import FastAPI , HTTPException , Depends
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import auth

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_current_user_id(user:dict=Depends(auth.get_current_user)):
    return user["user_id"]

import data_base
data_base.create_tables()

class UserInfo(BaseModel):
    user:str
    password:str

class TaskData(BaseModel):
    title:str
    task:str

class TaskUpdate(BaseModel):
    text:str

@app.post("/sign_up")
def create_user(data:UserInfo):
   u= data_base.create_account(data.user,data.password)
   if not u:
       raise HTTPException(status_code=404)
   return u

@app.post("/log_in")
def login_user(data:UserInfo):
    log_id=data_base.authenticate_user(data.user,data.password)
    if not log_id:
         raise HTTPException(status_code=404)
    token=auth.create_access_token(user_id=log_id["user_id"])
    return {"access_token":token,"token_type":"bearer"}

@app.post("/new_task")
def create_task(data:TaskData,id=Depends(get_current_user_id)):
  a= data_base.create_task(data.title,data.task,id)
  if not a:
      raise HTTPException(status_code=404)
  return a

@app.get("/home")
def get_all_tasks(id:int=Depends(get_current_user_id)):
     return data_base.get_active_tasks(id)

@app.get("/show/{id_u}")
def get_task(id_u:int,id:int=Depends(get_current_user_id)):
    if data_base.get_task(id_u,id)==None:
      raise HTTPException (status_code=404)
    return data_base.get_task(id)

@app.put("/change/{id_u}")
def update_task(data:TaskUpdate,id_u:int,id:int=Depends(get_current_user_id)):
       b= data_base.update_task(id,data.text,id_u)
       if not b:
        raise HTTPException (status_code=404)
       return b

@app.delete("/del/{id_u}")
def delete_task(id_u:int,id:int=Depends(get_current_user_id)):
      c= data_base.delete_task(id,id_u)
      if not c:
       raise HTTPException (status_code=404)
      return c

@app.put("/done/{id_u}")
def complete_task(id_u:int,id:int=Depends(get_current_user_id)):
     d= data_base.complete_task(id,id_u)
     if not d:
       raise HTTPException (status_code=404)
     return d

@app.get("/done_tasks/")
def get_completed_tasks(id:int=Depends(get_current_user_id)):
        return data_base.get_completed_tasks(id)

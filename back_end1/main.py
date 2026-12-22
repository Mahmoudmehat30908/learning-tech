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
def check_id(user:dict=Depends(auth.current_user)):
    return user["user_id"]
import data_base
data_base.make_tb()
class user_info(BaseModel):
    user:str
    password:str

class take_data(BaseModel):
    title:str
    task:str
    id_user:int

class update(BaseModel):
    text:str
@app.post("/sign_up")
def new_user(data:user_info):
   u= data_base.add_acc(data.user,data.password)
   if not u:
       raise HTTPException(status_code=404)
   return u
@app.post("/log_in")
def log(data:user_info):
    log_id=data_base.login(data.user,data.password)
    if not log_id:
         raise HTTPException(status_code=404)
    token=auth.current_user(user_id=log_id["user_id"])
    return {"access_token":token,"token_type":"bearer"}

@app.post("/new_task")
def new_task(data:take_data):
  
  a= data_base.add_data(data.title,data.task,data.id_user)
  if  not a :
      raise HTTPException(status_code=404)
  return a

@app.get("/home")
def all_task(id:int=Depends(check_id)):
     
      
     return  data_base.all_tasks(id) 
  
@app.get("/show/{id_u}")
def one(id:int,id_u:int):
  
    
    if data_base.one_task(id_u,id=Depends(check_id))==None:
      raise HTTPException (status_code=404)
    return data_base.one_task(id)
    

  

@app.put("/change/{id_u}")
def ch(data:update,id_u:int,id:int=Depends(check_id)):
  
       b= data_base.upd(id,data.text,id_u)
       if not b:
 
        raise HTTPException (status_code=404)
       return b

@app.delete("/del/{id_u}")
def dell(id_u:int,id:int=Depends(check_id)):

      c= data_base.delete1(id,id_u)
      if not c:
       raise HTTPException (status_code=404)
      return c

@app.put("/done/{id_u}")
def done(id_u:int,id:int=Depends(check_id)):

     d= data_base.d_task(id,id_u)
     if not d:
       raise HTTPException (status_code=404)
     return d

@app.get("/done_tasks/")
def show_all(id:int=Depends(check_id)):

        return data_base.show_d(id)

from fastapi import FastAPI , HTTPException ,Depends
from pydantic import BaseModel
import database
import auth
app=FastAPI()
class user_info(BaseModel):
    name:str|None=None
    user_name:str
    password:str
    type:str|None=None
database.make_table()
class slot_info(BaseModel):
    id_slot:int | None=None
    cost:float|None=None
    specialization:str|None=None
    time:str|None=None
def check_p(user:dict=Depends(auth.current_user())):
      if user["user_type"]!="patient":
        raise HTTPException(status_code=403)
      return  user["user_id"]
def check_d(user:dict=Depends(auth.current_user())):
    
    if user["user_type"]!="doctor":
        raise HTTPException(status_code=404)
    return user["user_id"]

@app.post("/signup")
def make_acc(data:user_info):
    u=database.signup(data.name,data.user_name,data.password,data.type)
    if not u :
        raise HTTPException(status_code=404)
    return u
@app.post("/login")
def into_acc(data:user_info):
    m=database.login(data.user_name,data.password)
    if not m:
        raise HTTPException(status_code=400)
    token=auth.create_token(user_id=m["Id_user"],user_type=m["Type"])
    return {"access_token":token,"token_type":"bearer"}
@app.post("/add_slot")
def add_s(data:slot_info,id=Depends(check_d)):
    n=database.add_slots(data.cost,data.time,data.specialization,id)
    if not n:
        raise HTTPException(status_code=404)
    return n
@app.get("/all_avilable")#{id}
def show_p():#id=Depends(check_p))
   c= database.show_slots_p()
   if not c :
       raise HTTPException(status_code=404)
   return c
@app.put("/buy")
def use(data:slot_info,id=Depends(check_p)):
    h=database.use_slot(data.id_slot,id)
    if not h:
        raise HTTPException(status_code=404)
    return h
@app.get("/info_slots")
def show(id=Depends(check_d)):
    o=database.show_slots_d(id)
    if not o:
        raise HTTPException(status_code=404)
    return o
@app.put("/change_cost")
def cost(data:slot_info,id=Depends(check_d)):
    i=database.update_cost(data.cost,id,data.id_slot)
    if not i :
        raise HTTPException(status_code=404)
    return i
@app.put("/change_time")
def time(data:slot_info,id=Depends(check_d)):
    k=database.update_time(data.time,id,data.id_slot)
    if not k:
        raise HTTPException(status_code=404)
    return k
        
@app.delete("/delete_slot/d")
def dele_d(data:slot_info,id=Depends(check_d)):
    f=database.delete_slot_d(id,data.id_slot)
    if not f:
      raise HTTPException(status_code=404)
    return f
@app.delete("/delete_slot/p")
def dele_p(data:slot_info,id=Depends(check_p)):
    r=database.delete_slot_p(id,data.id_slot)
    if not r:
        raise HTTPException (status_code=404)
    return r
from fastapi import FastAPI , HTTPException ,Depends
from pydantic import BaseModel
import database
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
def check_p(id):
    check=database.check_type(id)
    if check!="patient":
        raise HTTPException(status_code=403)
    return id
def check_d(id):
    check=database.check_type(id)
    if check!="doctor":
        raise HTTPException(status_code=404)
    return id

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
        raise HTTPException(status_code=404)
    return m
@app.post("/add_slot/{id}")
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
@app.put("/buy /{id}")
def use(data:slot_info,id=Depends(check_p)):
    h=database.use_slot(data.id_slot,id)
    if not h:
        raise HTTPException(status_code=404)
    return h
@app.get("/info_slots/{id}")
def show(id=Depends(check_d)):
    o=database.show_slots_d(id)
    if not o:
        raise HTTPException(status_code=404)
    return o
@app.put("/change_cost/{id}")
def cost(data:slot_info,id=Depends(check_d)):
    i=database.update_cost(data.cost,id,data.id_slot)
    if not i :
        raise HTTPException(status_code=404)
    return i
@app.put("/change_time/{id}")
def time(data:slot_info,id=Depends(check_d)):
    k=database.update_time(data.time,id,data.id_slot)
    if not k:
        raise HTTPException(status_code=404)
    return k
        

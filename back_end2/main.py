from fastapi import FastAPI , HTTPException ,Depends 
from pydantic import BaseModel
import database
app=FastAPI()
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import auth
@app.get("/")
def home():
    return FileResponse("index.html")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
def check_seller(user:dict=Depends(auth.take_current_acc)):
   
   if user["type"]!="seller":
      raise HTTPException(status_code=403)
   return user["user_id"]
def check_cus(user:dict=Depends(auth.take_current_acc)):
   
   if user['type']!="customer":
      raise HTTPException(status_code=403)
   return user["user_id"]

database.mk_tb()
class signup(BaseModel):
    user_name:str
    password:str
    type:str
class login(BaseModel):
    user_name:str
    password:str
class product_data(BaseModel):
    id_p:int |None=None
    name:str| None=None
    price:float
    amount:int
class buy(BaseModel):
    product_inf:int
    amount:int
@app.post("/makeaccount")
def signup1(data:signup):
   u= database.signup(data.user_name,data.password,data.type)
   if  not u :
    raise HTTPException(status_code=404)
   return u
@app.post("/login")
def login1(data:login):
   a=database.login(data.user_name,data.password)
   if not a :
      raise HTTPException(status_code=404)
   token=auth.make_token(user_id=a["id_user"],type=a["type"])
   return {"access_token":token,"token_type":"bearer"}
@app.get("/all_products")
def all_data(id):
   b=database.all_product(id)
   
   return b
@app.put("/change_price")
def chang_price(data:product_data,id=Depends(check_seller)):
 
   c=database.change_price(data.price,id,data.id_p)
   if not c:
      raise HTTPException(status_code=404)
   return c
 
 
@app.put("/change_amount")
def change_price(data:product_data,id=Depends(check_seller)):

   d=database.change_amount(data.amount,id,data.id_p)
   if not d:
      raise HTTPException(status_code=404)
   return d

@app.put("/buy")
def buy_bro(data:buy,id=Depends(check_cus)):

   y=database.buy(data.product_inf,data.amount,id)
   if not y:
      raise HTTPException(status_code=404)
   return y

@app.get("/sellershow")
def seller(id=Depends(check_seller)):
 
   m=database.seller(id)
   if not m :
      raise HTTPException(status_code=404)
   return m
 
@app.post("/addpr")
def add(data:product_data,id=Depends(check_seller)):
  
    o=database.add_p(data.name,data.price,data.amount,id)
    if not o:
       raise HTTPException(status_code=404)
    return o

    
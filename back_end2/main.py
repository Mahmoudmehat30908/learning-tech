from fastapi import FastAPI , HTTPException ,Depends 
from pydantic import BaseModel
import database
app=FastAPI()
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

@app.get("/")
def home():
    return FileResponse("index.html")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
def check_seller(id):
   user_check=database.get_type(id)
   if user_check!="seller":
      raise HTTPException(status_code=403)
   return id
def check_cus(id):
   user_check=database.get_type(id)
   if user_check!="customer":
      raise HTTPException(status_code=403)
   return id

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
   return a
@app.get("/all_products/{id}")
def all_data(id):
   b=database.all_product(id)
   
   return b
@app.put("/change_price/{id}")
def chang_price(data:product_data,id=Depends(check_seller)):
 
   c=database.change_price(data.price,id,data.id_p)
   if not c:
      raise HTTPException(status_code=404)
   return c
 
 
@app.put("/change_amount/{id}")
def change_price(data:product_data,type,id=Depends(check_seller)):

   d=database.change_amount(data.amount,id,data.id_p)
   if not d:
      raise HTTPException(status_code=404)
   return d

@app.put("/buy/{id}")
def buy_bro(type,data:buy,id=Depends(check_cus)):

   y=database.buy(data.product_inf,data.amount,id)
   if not y:
      raise HTTPException(status_code=404)
   return y

@app.get("/sellershow/{id}")
def seller(type,id=Depends(check_cus)):
 
   m=database.seller(id)
   if not m :
      raise HTTPException(status_code=404)
   return m
 
@app.post("/addpr/{id}")
def add(data:product_data,type,id=Depends(check_seller)):
  
    o=database.add_p(data.name,data.price,data.amount,id)
    if not o:
       raise HTTPException(satus_code=404)
    return o

    
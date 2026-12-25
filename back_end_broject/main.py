from fastapi import FastAPI , HTTPException , Depends
from pydantic import BaseModel
import auth
import database
app=FastAPI()
database.make_tables()
class MakeAccoount(BaseModel):
    name:str
    user_name:str
    password:str
    role:str
class login(BaseModel):
    user_name:str
    password:str
class Book_input(BaseModel):
    name_book:str
    type:str
    price_sold:int
    price_Borrow:int
    amount:int
class Book_output(BaseModel):
    writer_name:str
    book_name:str
    Brice_sold:float
    Brice_Borrow:float
    type:str
    amount:int
def check_writer(user:dict=Depends(auth.check_account)):
    if user['Type']!='writer':
        raise HTTPException(status_code=403)
    return user['Id_User']
def check_vaild_reader(user:dict=Depends(auth.check_account)):
    
    if user["Type"].lower()!='reader':
        raise HTTPException(status_code=403,detail="no vaild to do this task")
    if database.is_blocked(user['Id_User']) is None:
        raise HTTPException(status_code=401,detail="no account")#غيري منطقي عشان الداله ده بتظهر بعد ما بيعمل الحساب فازاي مفيش اي دي لاكونت ده فده خطا مستحيل يحصل
    if database.is_blocked(user['Id_User'])==1:
        raise HTTPException(status_code=403,detail="block account")
    number=database.num_borrow(user["Id_User"])
    if number["number"]!=0:
        days=database.check_days(number["Copy"])
        if not days:
             raise HTTPException(status_code=403,detail="wrong data")#منطقيامش هيرجع فولس ابدا عشان لو عدي 20 هيوم هيحظره مش هيطلع ارور هو ممكن يرجع فولس لو عمليه فشلت وده مش هيحصل عشان احنا مدخلين نوع الداتا اجباري
    return user['Id_User']
@app.get("/home")
def show_all_books():
    e=database.show_Book()
    if e is None :
       raise HTTPException(status_code=404 , detail="no Books")
    return e
@app.post("/home/make_account")
def signup(data:MakeAccoount):
    u=database.signup(data.name,data.user_name,data.password,data.role)
    if not u :
        raise HTTPException(status_code=400,detail="Wrong data")
    return u 
@app.post("/home/to_account")
def login_acc(data:login):
    f=database.login(data.user_name,data.password)
    if not f :
        raise HTTPException(status_code=400,detail="wrong password or user_name")
    token=auth.create_token(type=f["Role"],id=f["Id_User"])
    return {"access_token":token,"token_type":"bearer"}
@app.post("/home/add_book")
def add_book(data:Book_input,id=Depends(check_writer)):
    i=database.add_book(id,data.type,data.price_sold,data.price_Borrow,data.name_book)
    if  i  is False:
        raise HTTPException(status_code=400,detail="wrong input")
    u=database.copies(data.amount,i["Id_Book"])
    if not u :
       raise HTTPException(status_code=404)
    return u
@app.post("/home/profile/add_money")
def add_money(money:float,id=Depends(check_vaild_reader)):
    e=database.add_money(id,money)
    if not e :
        raise HTTPException(status_code=400,detail="wrong input")
    return e
@app.put("/home/book_detiles/{id_book}/buy_book")
def buy_book(id_book:int,id=Depends(check_vaild_reader)):
    book=database.one_book(id_book)
    if book is None:
        raise HTTPException(status_code=404,detail="no Book ")
    r=database.buy_book(id,id_book)
    if not r:
        raise HTTPException(status_code=404,detail="no enough Balance or No enough copies")
    return r 
@app.put("/home/book_detiles/{id_book}/Borrow_book")
def Borrow_book(id_book:int,id=Depends(check_vaild_reader)):
    book=database.one_book(id_book)
    if book is None:
        raise HTTPException(status_code=404,detail="no Book ")
    t=database.Borrow(id,id_book)
    if not t :
        raise HTTPException(status_code=404)
    return t 
@app.get("/home/profile")
def profile_r(id=Depends(check_vaild_reader)):
    y=database.Profile_reader(id)
    if y is None:
         raise HTTPException(status_code=404,detail="no Book ")
        
    return y
@app.put("/home/profile/return_Book/{id_copy}")
def return_book(id_copy:int,id=Depends(check_vaild_reader)):
    book=database.one_book(id_copy)
    if book is None :
        raise HTTPException(status_code=404,detail="no Book ")
       
    r=database.return_book(id_copy,id)
    if not r :
        raise HTTPException(status_code=404)
    return r 

@app.get("/home/profile_writer")
def w_p(id=Depends(check_writer)):
    r=database.writer_pr(id)
    return r

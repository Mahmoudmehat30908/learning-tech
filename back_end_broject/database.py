import sqlite3
import bcrypt
database="libarary.db"
def connect():
    conn=sqlite3.connect(database)
    conn.row_factory=sqlite3.Row
    conn.execute("pragma foreign_keys=on;")
    return conn
def make_tables():
    with connect() as conn:
        table1="""
create table if not exists Users(Id_User integer primary key autoincrement,Name text not null , 
User_Name text not null unique,Password text not null , Balance float not null defualt 0 check(Balance>=0)
,Role text not null check(lower(Role) in ('writer','reader')),Is_Bloked integer not null defualt 0 )
        """
        table2="""
create table if not exists Books(Id_Book integer primary key autoincrement,Writer integer ,Type text not null ,
 Price_sold float not null  check(Price_sold>=0), Price_Borrow float not null check(price_Borrow>=0),foreign key (Writer) references Users (Id_User))
        """
        table3="""
create table if not exists Copies(Id_Copy integer primary key autoincrement , Book_Info integer ,Status text not null check(lower(Status)in ('available','sold','borrowed')),foreign key (Book_Info) references Books(Id_Book))
        """
        table4="""
create table if not exists Solds(Id_Sold integer primary key autoincrement,User_Info integer , Copy_Sold_Info integer,foreign key (User_Info) references User(Id_User),foreign key ( Copy_Sold_Info) referenced Copies(Id_Copy) )
        """
        table5="""
create table if not exists Borrowed(Id_Borrowed integer primary key autoincrement , User integer,Copy integer ,Date_Borrowed  text not null , Days_Borrowed integer not null,foreign key (User) references Users(Id_User) ,foreign key (Copy) references Copies (Id_Copy) )
        """
        conn=conn.execute(table1)
        conn=conn.execute(table2)
        conn=conn.execute(table3)
        conn=conn.execute(table4)
        conn=conn.execute(table5)

# tb info
#Users -Id_User-Name-User_Name-Password-Balance-Role-Is_Bloked
#Books -Id_Book-Writer(Id_user)-Type-Price_sold-Price_Borrow
#Copies -Id_Copy-Book_Info(Id_Book)-Status
#Solds  -Id_Sold-Copy_Sold_Info(Id_Copy)-User_Info(Id_User)
#Borrowed -Id_Borrowed-User(Id_User)-Copy(Id_Copy)-Days_Borrowed-Date_Borrowed
#signup , login , add_book,all_booked,buy_book,borrow_book,add money , make_copy
def signup(name,user_name,password,role):
    passw=password.encode("utf-8")
    salt=bcrypt.gensalt()
    hash_pass=bcrypt.hashpw(passw,salt).decode('utf-8')
    try:
        with connect()as conn:
            conn.execute("insert into Users (Name,User_Name,Password,Role) values(?,?,?,?)",(name,user_name,hash_pass,role))
            return True
    except sqlite3.Error as e:
        print(f"error{e}")
        return False
    finally:
        conn.close()
def login(user_name,password):
    passw=password.encode("utf-8")
    try:
        with connect()as conn:
            cursor=conn.execute("select Password from Users where User_name=?",(user_name,))
            row=cursor.fetchone()
            i=dict(row) if row else None
            if row is None:
                conn.close()
                return False
            stored_pass=i["Password"].encode('utf-8')
            if bcrypt.checkpw(passw,stored_pass):
                cursor=conn.execute("select Id_User , Role , Is_Blocked from Users where User_name=?",(user_name,))
                row1=cursor.fetchone()
                conn.close()
                return dict(row1) if  row1 else None
            else:
                return False
    except sqlite3.Error as e:
        print(f"error{e}")
        return False
def add_book(id_writer,type ,price_sold,price_borrow):
    try:
        with connect() as conn :
            conn.execute("insert into Books(Writer,Type,Price_sold,Price_Borrow)values(?,?,?,?)",(id_writer,type,price_sold,price_borrow))
            return True
    except sqlite3.Error as e:
        print(f"error{e}")
        return False
def copies(number:int,id_book,status):
    for i in range(number):
        try:
            with connect() as conn:
                conn.execute("insert into Copies (Book_In,Status) values(?,?)",(id_book,status))
                return True
        except sqlite3.Error as e:
            print(f'error{e}')
            return False
def add_money(id_user,money):
    try:
     with connect() as conn:
         conn.execute("update Users set Balance=Balance+? where Id_User=?",(money,id_user))      
         return True
    except sqlite3.Error as e:
        print(f"error{e}")
# def buy_book(id_user,id_copy):
#     with connect() as conn:
#         try:

#            cursor= conn.execute(" update Copies set Status=? where Id_Copy=? and Status=? ",('sold',id_copy,'available'))
#            conn.execute("select Users.Balance where ")
#            if cursor.rowcount==0:
#                conn.close()
#                return False 
#            cursor=conn.execute("select ")
#            conn.execute("insert into Solds (Copy_Sold_Info,User_Info) values(?,?)",(id_copy,id_user))
          


        
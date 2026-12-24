import sqlite3 
import bcrypt
from datetime import date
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
User_Name text not null unique,Password text not null , Balance float not null default 0 check(Balance>=0)
,Role text not null check(lower(Role) in ('writer','reader')),Is_Blocked integer not null default 0 )
        """
        table2="""
create table if not exists Books(Id_Book integer primary key autoincrement,Name_Book text unique not null,Writer integer ,Type text not null ,
 Price_sold float not null  check(Price_sold>=0), Price_Borrowed float not null check(price_Borrowed>=0),foreign key (Writer) references Users (Id_User))
        """
        table3="""
create table if not exists Copies(Id_Copy integer primary key autoincrement , Book_Info integer ,Status text default 'available' check(lower(Status)in ('available','sold','borrowed')),foreign key (Book_Info) references Books(Id_Book))
        """
        table4="""
create table if not exists Solds(Id_Sold integer primary key autoincrement,User_Info integer , Copy_Sold_Info integer,foreign key (User_Info) references Users(Id_User),foreign key ( Copy_Sold_Info) references Copies(Id_Copy) )
        """
        table5="""
create table if not exists Borrowed(Id_Borrowed integer primary key autoincrement , User integer,Copy integer ,Date_Borrowed  text not null,fine_payed real default 0.0 , Days_Borrowed integer default 0,Is_Return integer  default 0,foreign key (User) references Users(Id_User) ,foreign key (Copy) references Copies (Id_Copy) )
        """
        conn.execute(table1)
        conn.execute(table2)
        conn.execute(table3)
        conn.execute(table4)
        conn.execute(table5)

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
    finally:
        conn.close()
def add_book(id_writer,type ,price_sold,price_borrow,name_book):
    try:
        with connect() as conn :
            conn.execute("insert into Books(Writer,Type,Price_sold,Price_Borrowed,Name_Book)values(?,?,?,?,?)",(id_writer,type,price_sold,price_borrow,name_book))
            cursor=conn.execute("select Id_Book from Books where Name_Book=?",(name_book,))
            return dict(cursor.fetchone()) 
    except sqlite3.Error as e:
        print(f"error{e}")
        return False
def copies(number:int,id_book):
    with connect() as conn:
     for i in range(number):
        try:
           
                conn.execute("insert into Copies (Book_Info) values(?)",(id_book,))
                
        except sqlite3.Error as e:
            print(f'error{e}')
            return False
     return True
def add_money(id_user,money):
    try:
     with connect() as conn:
         conn.execute("update Users set Balance=Balance+? where Id_User=?",(money,id_user))      
         return True
    except sqlite3.Error as e:

        print(f"error{e}")
        return False
def buy_book(id_user,id_book):
    with connect() as conn:
        try:
            cursor=conn.execute("select Copies.Id_Copy ,Books.Writer,Books.Price_sold from Copies inner join Books on Copies.Book_Info = Books.Id_Book where Copies.Status=? and Books.ID_Book=? limit 1 ",("available",id_book))
            row=cursor.fetchone()
            if row is None :
                return False
            i= dict(row)
            cursor=conn.execute("select Balance from Users where Id_User=? and  Is_Blocked=0",(id_user,))
            row2=cursor.fetchone()
            if row2 is None:
                return False
            u=dict(row2)
            if u["Balance"]>=i["Price_sold"]:
                cursor=conn.execute("update Users set Balance=Balance-? where Id_User=? ",(i["Price_sold"],id_user))
                if cursor.rowcount==0:
                    return False
                conn.execute("update Copies set Status=? where Id_Copy=? and Status='available'  ",("sold",i["Id_Copy"]))
                conn.execute("insert into Solds (Copy_Sold_Info,User_Info)values(?,?)",(i["Id_Copy"],id_user))
                conn.execute("update Users set Balance=Balance+? where Id_User=?",(i["Price_sold"],i["Writer"]))
                return True
            else:
              return False
        except sqlite3.Error as e:
            print(f"error{e}")
            return False
        finally:
            conn.close()
    
def Borrow(id_user,id_book):
    with connect() as conn:
        try:
            cursor=conn.execute("select Copies.Id_Copy ,Books.Writer, Books.Price_Borrowed from Copies inner join Books on Copies.Book_Info=Books.Id_Book where Books.Id_Book=? and Copies.Status='available' limit 1",(id_book,))
            row=cursor.fetchone()
            if row is None:
                return False
            i=dict(row)
            cursor=conn.execute("select Balance from Users where Id_User=? and Is_Blocked=0",(id_user,))
            row2=cursor.fetchone()
            if row2 is None:
                return False
            u=dict(row2)
            if u["Balance"]>=i["Price_Borrowed"]:
                conn.execute("update Users set Balance=Balance-? where Id_user=?",(i["Price_Borrowed"],id_user))
                conn.execute("update Copies set Status=? where Id_Copy=? ",("borrowed",i["Id_Copy"]))
                today=date.today().isoformat()
                conn.execute("insert into Borrowed (User,Copy,Date_Borrowed) values (?,?,?)",(id_user,i["Id_Copy"],today))
                conn.execute("update Users set Balance=Balance+? where Id_User=?",(i["Price_Borrowed"],i["Writer"]))
                return True
            else:
                return False
        except sqlite3.Error as e:
            print(f'error{e}')
            return False
def check_days(id_copy):
    with connect() as conn :
        try:
            cursor=conn.execute("select Date_Borrowed ,fine_payed, User from Borrowed where Copy=?",(id_copy,))
            row=cursor.fetchone()
            i=dict(row)
            now_day=date.today()
            date_b=date.fromisoformat(i["Date_Borrowed"])
            days=(now_day-date_b).days
            conn.execute("update Borrowed set Days_Borrowed=?  where  Copy=?",(days,id_copy))
            cursor= conn.execute("select Books.Writer  from Books inner Join Copies on Books.Id_Book=Copies.Book_info where Copies.Id_Copy=?",(id_copy,))
            c=dict(cursor.fetchone())
            cursor=conn.execute("select Days_Borrowed from Borrowed where Copy=? ",(id_copy,))
            u=dict(cursor.fetchone())
            if u['Days_Borrowed']<=7:
                return True
            elif u["Days_Borrowed"]<=20:
                fee=(u["Days_Borrowed"]-7)*20
                diff=fee-i["fine_payed"]
                if diff>0:
                 cursor=conn.execute("select Balance from Users where Id_user=?",(i["User"],))
                 n=dict(cursor.fetchone())
                 if n["Balance"]>diff:
                    conn.execute("update Users set Balance=Balance-? where Id_User=? ",(fee,i["User"]))
                    conn.execute("update Users set Balance=Balance+? where Id_User=?",(fee,c['Writer']))
                    conn.execute("update Borrowed set fine_payed=fine_payed+? where Copy=?",(fee,id_copy))
            else:
                conn.execute("update Users set Is_Blocked=? where Id_User=?",(1,i["User"]))
            return True
        except sqlite3.Error as e:
            print(f'error{e}')
            return False
        finally:
            conn.close()
def return_book(id_copy,id_user):
    with connect() as conn:
        try:
          cursor=conn.execute("select User , Copy , Days_Borrowed from Borrowed where Copy=?",(id_copy,))
          row=cursor.fetchone()
          if row is None:
              return None
          u=dict(row)
          
          conn.execute("update Copies set Status='available' where Id_Copy=?",(u["Copy"],))
          conn.execute("update Borrowed set Is_Return=1 where Copy=? and Is_return=0 and user=?",(u['Copy'],id_user))
          return True
        except sqlite3.Error as e:
            print(f"error {e}")
            return False
        finally:
            conn.close()

def is_blocked(id_user):
    with connect() as conn:
     try:
        cursor=conn.execute("Select Is_Blocked from Users where Id_User=? ",(id_user,))
        row=cursor.fetchone()
        if row is None:
            return None
        i=dict(row)
        return i["Is_Blocked"]
     finally:
      conn.close()
        
    conn.close()
def show_Book():
    try:
        with connect() as conn:
            cursor=conn.execute("select Users.Name ,Books.Name_Book, Books.Price_Borrowed ,Books.Id_Book, Books.Price_sold,Books.Writer,Books.Type,count(Copies.Id_Copy) from Books inner join Users on Users.Id_user=Books.Writer  left join Copies on Books.Id_Book=Copies.Book_Info and Copies.Status='available' group by Books.Id_Book ")
            rows=cursor.fetchall()
            if rows is None :
                return None
            return [dict(row) for row in rows]
        
    finally:
        conn.close()
    
        
def one_book(id_book):
    with connect() as conn:
        try:
            cursor=conn.execute("select Users.Name ,Books.Name_Book, Books.Price_Borrowed ,Books.Id_Book, Books.Price_sold,Books.Writer,Books.Type,count(Copies.Id_Copy) from Books inner join Users on Users.Id_user=Books.Writer   left join Copies on Books.Id_Book=Copies.Book_Info and Copies.Status='available'  where Books.Id_Book=? group by Books.Id_Book ",(id_book,))
            row=cursor.fetchone()
            if row is None :
                            return None
            return dict(row)
        finally:
            conn.close()
def Profile_reader(id_user):
    with connect() as conn:
        try:
            cursor=conn.execute("select Books.Name_Book , Copies.Book_Info, Copies.Status, Copies.Id_Copy, Borrowed.User,Borrowed.Days_Borrowed,Borrowed.Date_Borrowed from Books inner join Copies on Books.Id_Book=Copies.Book_Info inner join Borrowed on Borrowed.Copy=Copies.Id_Copy where Borrowed.User=? ",(id_user,))
            rows=cursor.fetchall()
            if rows is None :
                    return None
            return [dict(row) for row in rows]
        
        finally:
          conn.close()
def num_borrow(id_user):
    with connect() as conn:
     try:
         cursor=conn.execute("select count(*)  as number ,Copy from Borrowed where User=? and Is_Return=0",(id_user,))
         row=cursor.fetchone()
         if row is None:
             return None
         i= dict(row)
         return i 
     finally:
         conn.close()

def writer_pr(id_user):
    with connect() as conn:
        try:
            cursor=conn.execute("select Name , Balance from Users where Id_User=?",(id_user,))
            row=cursor.fetchone()
            if row is None:
                return None
            i=dict(row) if row else None

            cursor=conn.execute("select Books.Name_Book , Copies.Status from Books left join Copies on Books.Id_Book=Copies.Book_Info where Books.Writer=?",(id_user,))
            rows=cursor.fetchall()
            u=[dict(row) for row in rows]
           
            return i , u
        finally:
            conn.close()
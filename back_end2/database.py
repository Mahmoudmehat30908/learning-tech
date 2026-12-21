import sqlite3
import bcrypt
file="shop.db"
def connect():
    conn=sqlite3.connect(file)
    conn.row_factory=sqlite3.Row
    conn.execute("pragma foreign_keys=on;")
    return conn
def mk_tb():
    with connect()as conn:
        conn.execute("""create table  if not exists users (id_user integer primary key autoincrement,
        user_name text unique not null , password text not null, type text check(lower(type) in ('customer','seller')) )
        """)
        conn.execute("create table if not exists products (id_p integer primary key autoincrement , name text not null, price real check(price>0) ,amount integer check(amount>=0) , id_seller, foreign key (id_seller) references users(id_user))")
        conn.execute("create table if not exists sales (id_s integer primary key autoincrement,product integer,amount integer,id_cus integer, foreign key (id_cus) references users(id_user),foreign key (product) references products (id_p))")

# """
# ================ ملخص الجداول والأعمدة ================

# 1. users:
#    - id_user   (int - PK)
#    - user_name (str - UNIQUE)
#    - password  (str)
#    - type      (str: 'customer' or 'seller')

# 2. products:
#    - id_p      (int - PK)
#    - name      (str)
#    - price     (float > 0)
#    - amount    (int >= 0)
#    - id_seller (int - FK -> users.id_user)

# 3. sales:
#    - id_s      (int - PK)
#    - product   (int - FK -> products.id_p)
#    - amount    (int)
#    - id_cus    (int - FK -> users.id_user)

# ========================================================
# """
def signup(user_name:str,password:str,type:str):
    with connect() as conn :
        passw=password.encode("utf-8")
        salt=bcrypt.gensalt()
        hash=bcrypt.hashpw(passw,salt)
        hash_pass=hash.decode("utf-8")
        try :
            conn.execute("insert into users (user_name,password,type)values(?,?,?)",(user_name,hash_pass,type))
            return True
        except sqlite3.Error as e:
         print(f"erroe {e}")
         return False
        finally:
            conn.close()
def login(user_name:str,password:str):
    conn=connect()
    cursor=conn.execute("select password from users where user_name=? ",(user_name,))
    row=cursor.fetchone()
    i = dict(row) if row else None
    if row is None:
        conn.close()
        return False
    ent_pass=password.encode("utf-8")
    stored_pass=i["password"].encode("utf-8")
    if bcrypt.checkpw(ent_pass,stored_pass):
        cursor=conn.execute("select id_user , type from users where user_name=?",(user_name,))
        rows=cursor.fetchone()
        conn.close()
        return dict(rows) if rows else None
    else:
        conn.close()
        return False

    
def add_p(name,price,amount,id_user):
    with connect() as conn:
        try:
            conn.execute("insert into products (name,price,amount,id_seller) values(?,?,?,?) ",(name,price,amount,id_user))
            return True
        except sqlite3.Error as e:
            print(f"error:{e}")
            return False
        finally:
            conn.close()
def buy(product_id,amount_bought,id_user):
    with connect()as conn:
        try:
            cursor= conn.execute("update products set amount=amount-? where id_p=? ",(amount_bought,product_id))
            if cursor.rowcount==0:
                return False
            conn.execute("insert into sales(product,amount,id_cus) values(?,?,?)",(product_id,amount_bought,id_user))
            return True
        except sqlite3.Error as e:
           print(f"error :{e}")
           return False
        finally:
            conn.close()
def change_amount(amount,id_user,id_p):
    with connect() as conn:
        try:
            cursor= conn.execute("update products set amount=? where id_seller=? and id_p=?",(amount,id_user,id_p))
            if cursor.rowcount==0:
                return False
            return True
        except sqlite3.Error as e:
            print(f"error:{e}")
            return False
        finally:
            conn.close()
def change_price(price,id_user,id_p):
    with connect() as conn:
        try:
            cursor= conn.execute("update products set price=? where id_seller=? and id_p=?",(price,id_user,id_p))
            if cursor.rowcount==0:
                return False
            return True
        except sqlite3.Error as e:
            print(f"error:{e}")
            return False
        finally:
            conn.close()
def all_product(id_user):
    conn=connect()
    cursor=conn.execute("select name , amount, price from products where id_seller=?",(id_user,))
    rows=cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
def seller(user_id):
    conn=connect()
    cursor=conn.execute("select  products.name,sum(sales.amount),sales.id_cus,count(sales.product) from sales inner join products on sales.product=products.id_p where products.id_seller=? group by sales.id_cus order by count(sales.product)",(user_id,))
    rows=cursor.fetchall()
    conn.close()
    return[dict(row) for row in rows]
def cus(id_user):
    conn=connect()
    cursor=conn.execute("select products.name, sales.amount,products.id_seller from products inner join sales on products.id_p=sales.product where sales.id_cus=?  ",(id_user,))
    rows=cursor.fetchall()
    conn.close()
    return[dict(row) for row in rows]
def get_type(id_user):
   
        conn=connect()
        cursor=conn.execute("select type from users where id_user=?",(id_user,))
        rows=cursor.fetchone()
        conn.close()
        return rows["type"] if rows else None
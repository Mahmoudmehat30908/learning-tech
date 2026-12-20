import sqlite3
file="task.db"
def connec():
  conn=sqlite3.connect(file)
  conn.row_factory=sqlite3.Row
  conn.execute("pragma foreign_keys=on ;")
  return conn
def make_tb():
  with connec() as conn:
   conn.execute("create table if not exists users (user_id integer primary key AUTOINCREMENT,user_name text  unique not null,password text not null )")
   conn.execute("create table if not exists task_tb (id integer primary key AUTOINCREMENT,title   not null,task  not null,task_done bool default 0  ,user_key integer,foreign key (user_key) references users(user_id),UNIQUE(title, user_key))")
   conn.execute("create table if not exists done_task (id_d integer primary key AUTOINCREMENT,id_connect integer, foreign key (id_connect)  references task_tb (id) on delete cascade)")
def add_acc(name:str,password):
   try:
      with connec() as conn:
         conn.execute("insert  into users (user_name,password) values(?,?)",(name,password))
      
         return True
   except sqlite3.Error as e:
       print(f"database error : {e}")
       return False

def login(user_name:str,password):
   conn=connec()
   cursor=conn.execute("select user_id from users where user_name=? and password=?",(user_name,password))
   rows=cursor.fetchone()
   conn.close()
   return dict(rows) if rows else None
def add_data(title:str,task:str ,id:int):
   try:
     with connec() as conn:
      conn.execute("insert into task_tb (title,task,user_key) values(?,?,?)on conflict (title, user_key) do update set task=excluded.task",(title,task,id))
     
     
     return True 
   except sqlite3.Error as e :
      print(f"database error : {e}")
      return False
def all_tasks(id):
    conn=connec()
    
    cursor=conn.execute("select * from task_tb where task_done=? and user_key=?  ",(False,id))
    rows=[dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows

def one_task(id:int,user_id):
    conn=connec()
    cursor=conn.execute("select * from task_tb where  id=? and task_done=? and user_key=?",(id,False,user_id))
    row= cursor.fetchone()
    conn.close()
    return dict(row) if row else None
    
def delete1(id:int,user_id):
    with connec() as conn:
        cursor= conn.execute("delete from task_tb where id=? and user_key=?",(id,user_id))
        deleted=cursor.rowcount>0
    conn.close()
    return deleted
def d_task(id:int,user):
    try:
       with connec() as conn:
                cursor=conn.execute("update task_tb set task_done=? where id=? and user_key=?",(True,id,user))
                if cursor.rowcount==0:
                  
                   return False
                conn.execute("insert into done_task (id_connect) values (?)",(id,))
                
                return True
    except sqlite3.Error as e :
       print(f"database error :{e}")   
       return False
    
    
def show_d(id):
    conn=connec()
    
    cursor=conn.execute("select task_tb.title,task_tb.task,done_task.id_connect from task_tb inner join done_task on task_tb.id=done_task.id_connect where user_key=?",(id,))
    rows=[dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows
    


def upd(id:int,task:str,id_u):
   with connec() as conn:
    
    cursor=conn.execute("update task_tb set task=? where id=? and user_key=?",(task,id,id_u))
    update=cursor.rowcount>0
    conn.close()
    return update


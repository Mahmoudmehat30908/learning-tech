import sqlite3
import bcrypt
file="hospital.db"
def connect():
    conn=sqlite3.connect(file)
    conn.row_factory=sqlite3.Row
    conn.execute("pragma foreign_keys=on;")
    return conn
def make_table():
# Users --> Id_user(integer) Name , User_name , Password , Type
#Avilable_slots -->Id_slot , Time , Cost ,Specialization , Doctor (Id_user )
#Appointments --> Id_Appointment , Appointment(Id_slot),Patient(Id_user)

    with connect() as conn:
        tb1="""
create table if not exists Users (Id_user integer primary key autoincrement,
User_name text not null unique, Password text not null,Name text not null,
Type text check(lower(type) in('doctor','patient'))
)
        """
        tb2="""
create table if not exists Avilable_slots(Id_slots integer primary key autoincrement,
Time text not null ,Cost float check(cost>=0),Specialization text not null,is_booked bool default 0,Doctor integer ,
 foreign key (Doctor) references Users(Id_user))
         """
        tb3="""
create table if not exists Appointments(Id_appointment integer primary key autoincrement,
Appointment integer, patient integer,foreign key (Appointment) references Avilable_slots(Id_slots),
foreign key (Patient) references Users(Id_user))
        """
        conn.execute(tb1)
        conn.execute(tb2)
        conn.execute(tb3)
        
def signup(name:str,user_name:str,password:str,type:str):
    passw=password.encode('utf-8')
    salt=bcrypt.gensalt()
    hash=bcrypt.hashpw(passw,salt)
    hash_pass=hash.decode('utf-8')
    with connect() as conn:
        try :
            conn.execute("insert into Users (Name,User_name,Password,Type) values(?,?,?,?)",(name,user_name,hash_pass,type))
            return True
        except sqlite3.Error as e:
            print(f"error {e}")
            return False
        finally:
             conn.close()
def login(user_name:str,password:str):
           conn= connect()
           cursor=conn.execute("select user_name,Password from Users where User_name=? ",(user_name,))
           row=cursor.fetchone()
           i=dict(row) if row else None
           if row is None:
                conn.close()
                return False
           ent_password=password.encode('utf-8')
           stored_pass=i["Password"].encode('utf-8')
           if bcrypt.checkpw(ent_password,stored_pass):
                cursor=conn.execute("select Id_user , Type from Users Where User_name =?",(user_name,))
                row2=cursor.fetchone()
                conn.close()
                return dict(row2) if row2 else None
                
           else:
                conn.close()
                return False
          


def check_type(id_user:int):
     conn=connect()
     cursor=conn.execute("select Type from Users where Id_user=?",(id_user,))
     row1=cursor.fetchone()
     conn.close()
     return row1["Type"] if row1 else None
def add_slots(cost,time,specialization,id_user):
     with connect() as conn:
          try:
               conn.execute("insert into Avilable_slots(Cost,Time,Specialization,Doctor)values(?,?,?,?)",(cost,time,specialization,id_user))
               return True
          except sqlite3.Error as e:
               print(f"error{e}")
               return False
          finally:
               conn.close()
def show_slots_p():
     conn=connect()
     cursor=conn.execute("select Users.name,Avilable_slots.Specialization,Avilable_slots.Time,Avilable_slots.Cost from Users inner join Avilable_slots on Users.Id_user=Avilable_slots.Doctor where is_booked=? ",(0,))
     rows=cursor.fetchall()
     conn.close()
     return [dict(row) for row in rows]
def use_slot(Appointment:int,id_user:int):
     with connect() as conn:
          try:
               
              cursor= conn.execute("update   Avilable_slots set is_booked=? where Id_slots=? and is_booked=? ",(1,Appointment,0))
              if cursor.rowcount==0:
                   return False
              conn.execute("insert into Appointments (Appointment,Patient) values(?,?) ",(Appointment,id_user))
              return True
          except sqlite3.Error as e:
               print(f"error{e}")
               return False
          finally:
               conn.close()
def update_time(time,id_user,id_slot):
     with connect() as conn:
         try:
          cursor=conn.execute("update Avilable_slots set Time=? where Doctor=? and Id_slots=? ",(time,id_user,id_slot))
          if cursor.rowcount==0:
               return False
          return True
         except sqlite3.Error as e:
              print(f"error{e}")
              return False
         finally:
              conn.close()
        
def update_cost(cost,id_user,id_slot):
     with connect() as conn:
        try:
          cursor=conn.execute("update Avilable_slots set Cost=? where Doctor=? and Id_slots=?",(cost,id_user,id_slot))
          if cursor.rowcount==0:
               return False
          return True
        except sqlite3.Error as e:
             print(f"error {e}")
             return False
        finally:
             conn.close()
def show_slots_d(Id_user):
  
     conn=connect()
     cursor=conn.execute("select Id_slots , Cost,Time from Avilable_slots where Doctor=?",(Id_user,))
     rows=cursor.fetchall()
     conn.close()
     return [dict(row) for row in rows]
def delete_slot_d(id_user,id_slot):# محتاج تعديل بكره هنا
     with connect() as conn:
          try:
               cursor=conn.execute("delete  from Avilable_slots   where Doctor=? and Id_slots=? and is_booked=?",(id_user,id_slot,0))
               if cursor.rowcount==0:
                    return False
               return True
          except sqlite3.Error as e:
               print(f"error {e}")
               return False#اقفل كل الاتصالات
          finally:
               conn.close()
def delete_slot_p(id_user,id_slot):
     with connect() as conn:
      try:
          cursor=conn.execute("delete from Appointments where Appointment=? and Patient=?",(id_slot,id_user))
          if cursor.rowcount==0:
               return False
          conn.execute("update Avilable_slots set is_booked =? where Id_slots=? and is_booked=?",(0,id_slot,1))
          return True
      except sqlite3.Error as e:
           print(f"error{e}")
           return False
      finally:
           conn.close()
           
     
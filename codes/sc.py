my_friends = ["Ahmed", "Omar", "Ali", "Mona"]
suggested_users = ["Sara", "Ali", "Ziad", "Ahmed", "Nour"] 
count=len(suggested_users)
for i in suggested_users:
    if i in my_friends:
        print(f"aleardy {i} in your friends")
        count=count-1

print( f" new friends {count}")
####################################################################################################
paragraph = " The weather was unfair and the unhappy boy stayed in the room ".lower()
p1=paragraph.strip()
li=p1.split()
count_the=li.count("the")
count_un=0
for j in li :
    if "un" in j :
       count_un=+1
print(f"there are {count_the} 'the'  in that pragrap and {count_un} 'un'in that pragrap")
############################################################################################
number=int(input("enter number"))
count=0
for i in range(0,number+1):
     for n in range(1,i+1):
         if i%n==0:
             not_prime= True
             break
     total=0
     for l in str(i):
         total=total+int(l)
     if not not_prime and total%2==0:
         count=+1
print(count)
##########################################################################################################
age=int(input("enter your age:"))
distance=int(input("enter the distance"))
stu="yes" or "no"
while True:
    try:
      stu=input("you are student yes or no").lower()
      break
    except:
        print("unvaild input")
ticket=15
if distance>10:
    ticket=ticket+(distance*1.15)
if age<12 or age>60 :
    ticket=ticket*0.5
if stu=="yes":
    ticket=ticket*0.25
print(ticket)
##############################################################################################################


 
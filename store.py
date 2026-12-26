
import json
'''
containers={}
n=int(input("HOW MANY NAMES DO WANT TO ENTER: "))
for i in range(n):
  key=input("ENTER THE    IDS: ")
  value=input("ENTER THE NAME: ")
  containers[key]=value
#remove =input("ENTER THE TO REMOVE VALUE: ")
#del containers[remove]
for key, i in sorted (containers.items()):
    print("\nKEY " + key)
    print("value "  + i)'''
'''marks={'com':78, 'phy':89, 'che':67}
for key, value in marks.items():
    print(i)'''
'''nam1={'n1':'amos', 'n2':'dali', 'n3':'john'}
nam={'k':'jane', 'k1':'angela', 'k2':'van'}
names=[nam, nam1]
for na in names:
 print(na)'''
#empty list 
Container=[]
#number you want to enter
n=int(input("HOW MANY STUDENTS DO YOU WANT TO ENTER: "))
for i in range(n):
    id=input("    ENTER STUDENT ID: ")
    fullname=input("ENTER FULLNAME: ")
    age=int(input("  ENTER THE AGE: "))

    student_store={
            'id':id,
             'fullname':fullname,
             'age':age
    }

    Container.append(student_store)
    with open ('Container.json', 'w') as file:
        json.dump(Container, file)
#for i in Container:
   # print(i)
with open('Container.json','r') as on:
    loaded_data=json.load(on)
print(loaded_data)
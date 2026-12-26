import json
container=[]
marks=[]
def add_students():
  
 
  
  
  n=int(input("ENTER NUMBER OF STUDENTS DO YOU WANT TO ADD: "))
  for i in range(n):
    id=input("            ENTER THE ID: ")
    fullname=input("ENTER THE FULLNAME: ")
    age=int(input("      ENTER THE AGE: "))
    names={
        'id':id,
        'fullname':fullname,
        'age':age
    }

    container.append(names)
    with open('container.json', 'w') as file:
      json.dump(container, file)
 
  for t in range(3):
   sub1=input(f"ENTER FIRST SUBJECT : ")
   mark1=int(input(f"ENTER MARKS     :"))
   marks_container={
       'sub1':sub1,
        'mark1':mark1

  }
   marks.append(marks_container)
   with open('marks.json', 'w') as on:
     json.dump(marks, on)
def view_all_students():
  with open('marks.json', 'r') as ok:
    loaded_marks=json.load(ok)
    print(loaded_marks)
  with open('container.json', 'r') as od:
    loaded_container=json.load(od)
    print(loaded_container)
def update_student_name():
   up=int(input("HOW MANY STUDENT DO YOU WANT TO UPDATE: ")) 
   for i in range(up):
     key=input("      ENTER ID: ")
     name=input("ENTER THE NAME:")
     updated={
       'k':key,
        'name':name
     }
     container.append(updated)
  
def search():
  searched=input("ENTER THE ID TO SEARCH:")
  found=None
  for sea in container:
     if sea ==searched:
       print(sea)
     else:
       print("not found")
def delete():
  dele=input("ENTER ID TO DELETE STUDENT: ")
  for h in container:
     if h==dele:
         container.remove('dele')
     else:
       print("not found")
def average():
  sum=0
  number=len(marks)
  for key, value in marks:
      sum+=key
  try:
   average1=sum/number
  except ZeroDivisionError:
      print("YOU CAN'T DIVIDE BY ZERO ")
  else:
      print(f"AVERAGE IS {average1}")
     
  
def load_file():
  with open('marks.json', 'r') as ok:
      loaded_marks=json.load(ok)
      print(loaded_marks)
  with open('container.json', 'r') as od:
      loaded_container=json.load(od)
      print(loaded_container)
def search_course():
  course_search=input("ENTER THE COURSE TO SEARCH ")
  for i in marks:
   if i==course_search:
     print(i)
   else:
     print(f"{course_search} is not available")
def highest_score():
  if not marks:
    print("no marks avalaible")
    return
  highest=""
  top_score=-1
  for p , value in marks:
    if value > top_score:
      top_score=value
    print(top_score)

while True:
 

 print("1. Add a student")
 print("2. View all student ID")
 print("3. Search by student ID")
 print("4. Update student information ")
 print("5. Delete a student")
 print("6. Calculate a student's average")
 print("7. Find the student with the highest average")
 print("8. Saved records to a file ")
 print("9. Load saved records")
 print("10. Exit")
 

 chooses=int(input("CHOOSE OPTIONS 1 TO 10: "))
 
     
 if chooses==1:
    add_students()
 if chooses==2:
   view_all_students()
 if chooses==3:
   search()
 if chooses==4:
   update_student_name()
 if chooses==5:
   delete()
 if chooses==6:
   average()
 if chooses==7:
   highest_score()
 if chooses==9:
   load_file()
 if chooses==10:
    break 
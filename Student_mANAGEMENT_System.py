import json
while True:
 filename='names_of_students.json'
 try:
   with open(filename, 'r') as obk:
    names_of_students=json.load(obk)
 except:(FileNotFoundError,json.JSONDecodeError)
 else:
    print(names_of_students)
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
 chooses=int(input("ENTER WHAT YOU DO WANT TO DO: "))
 if chooses==10:
     break 
    
 list_age=[]
 marks={}

 names_of_students={}
 def addStudent(n):
    if  n==1:
        number=int(input("ENTER NUMBER OF STUDENTS YOU WANT ADD: "))
       
        for i in range(number):
         ID=input("ENTER  OF ID'S: ")
         fullname=input("ENTER THE FULLNAME: ")
         names_of_students[ID]=fullname
         age=int(input("ENTER AGE :"))
         list_age.append(age)
        filename1='marks.json'
        for i in range(3):
         subject=input("ENTER SUBJECT NAME: ")
         with open(filename1, 'w') as oh:
            json.dump(subject, oh)
         mark=int(input("ENTER THREE MARKS: "))
         with open(filename1, 'w') as op:
            json.dump(mark, op)

         marks[subject]=mark
        
        return names_of_students    

 totalStudent=addStudent(chooses)

 if chooses==2:
     print(totalStudent)
 if chooses==3:
   #search 
   search=input("TYPE ID TO SEARCH : ")  
   result=names_of_students.get(search, f"searched ID {search } not found")
   print(result)  
 file1='names_of_students.json'
 if chooses==4:
    IDS=input("ENTER  ID'S: ")
    with open(file1, 'w') as th:
       json.dump(IDS, th)
    
    fullname1=input("ENTER  THE FULLNAMES: ")
    with open(file1, 'w') as ob:
       json.dump(fullname1, ob)
    names_of_students[IDS]=fullname1
 if chooses==5:
    key=input("ENTER STUDENT KEY TO DELETE")
    del names_of_students[key]
 if chooses==6:
   
   total=0
   num1=len(marks)
   for i in marks:
       total+=marks
   try:
     average=total/num1
   except ZeroDivisionError:
    print("YOU CAN'T DIVIDE BY ZERO ")
   else:
       print(total/num1)
if chooses==7:
    def highest():
        ma=0
        for i in names_of_students:
          if ma > marks[i]:
             ma=marks[i]

        print(ma)
if chooses==8:
    filename='names_of_students.json'
    with open(filename, 'w') as obj:
         json.dump(names_of_students, obj)
    with open('marks.json', 'w') as oj:
         json.dump(marks, oj)


if chooses==9:
   filename='names_of_students.json'
   try:
      with open(filename, 'r') as obj:
        names_of_students=json.load(obj)
   except :(FileNotFoundError, json.JSONDecodeError)
   names_of_students={}
    

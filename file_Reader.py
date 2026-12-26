

while True:
    
    name=input("ENTER YOUR NAME: ")
    if name=="quit":
       break
    age=int(input("ENTER YOUR AGE: "))
    location=input("ENTER WHERE ARE YOU ARE SIDING: ")
    gender=input("ENTER YOUR GENDER: ")
    file_name='vip.txt'
    with open(file_name, 'a') as file_object:
     file_object.write(f" your name is {name}  \n")
     file_object.write(f" your age is {age} \n")
     file_object.write(f" your location is {location} \n")
     file_object.write(f" your gender is {gender}\n")
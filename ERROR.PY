
print("you suppose to enter two numbers! ")
num1=int(input("ENTER FIRST  NUMBER: "))
num2=int(input("ENTER SECOND NUMBER: "))
try:
 answer=num1 / num2
 print(answer)
except ZeroDivisionError:
 print("you can't  divide by zero ")


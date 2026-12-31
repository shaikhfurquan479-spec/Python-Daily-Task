#Task1
num = int(input("Enter a number :"))
if num > 0:
  print("Positive Number")
elif num < 0:
  print("Negative Number")
else:
  print("Zero")

#Task2
user = int(input("Enter a number :"))
if user % 2 == 0:
  print("Even Number")
else:
  print("Odd Number")

#Task3
user = int(input("Enter your age :"))
if user >= 18:
  print("ELigible to vote")
else:
  print("Not Eligible")


#Task4
student = int(input("Enter your marks :"))
if student >= 40:
  print("Exam Passed")
else:
  print("Exam Failed")


#Task5
amount = int(input("enter your amount :"))
discount = 600

if amount >= 5000:
  print("you are eligible for discount")

amount = amount - discount
print("Final payment you have to pay", amount)

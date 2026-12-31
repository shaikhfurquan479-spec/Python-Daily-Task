#Task 1:
a = [10,20,30]
b = [1,2,3]

result  = [i+j for i,j in zip(a,b)]
print(result)


# Task 2:
a = [10,50,30,50]
b = [20,40,40,70]

result = [i if i > j else j for i,j in zip(a,b)]
print(result)

#Task3 
employees = {
"Sumit": 60000,
"Rahul": 45000,
"Sneha": 75000,
"Sagar": 95000,
"Sonal": 35000,
"Shivani": 50000
}

result = [(name, salary) for name, salary in employees.items() if salary >= 40000 and salary <= 80000 and name.startswith("S")]
print(result)


#Task4
data = [10, "Python", -15, 20.5, 25, True, 30, None, 42, 50]
val = [i for i in data if type(i) == int if i > 0 if i % 5 == 0]
print(val)

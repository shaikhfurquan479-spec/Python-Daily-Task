# Day 05 For loops:-
# Q1:- count the specific character.

text = "aaabbbcddee"

for char in text:
  if text.count(char) == 1:
     print(char)
     break

# Q2:- Move the zero on the last.

numbers = [0, 5, 0, 3, 8, 0, 2]

result = []
zero_count = 0

for num in numbers:

    if num == 0:
        zero_count += 1

    else:
        result.append(num)

for i in range(zero_count):
    result.append(0)

print(result)

#Q3:- Count the uppercase,lowercase,digit and special character.

text = "Python@123ML"

uppercase = 0
lowercase = 0
digits = 0
special = 0

for char in text:

    if char.isupper():
        uppercase += 1

    elif char.islower():
        lowercase += 1

    elif char.isdigit():
        digits += 1

    else:
        special += 1

print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Characters:", special)
  

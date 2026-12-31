Day 02  Conditional Statements:

#Q1:- Write a Python program to validate an email address and classify it as Personal, Corporate, Educational, or Unknown based on its domain.

email = "furqan@yahoo.com"

parts = email.split("@")

if len(parts) == 2:

    username = parts[0]
    domain = parts[1].lower()

    if username == "" or domain == "":
        print("Invalid Email")

    elif domain in ["yahoo.com", "outlook.com"]:
        print("Personal Email")

    elif domain == "company.com":
        print("Corporate Email")

    elif domain == "university.edu":
        print("Educational Email")

    else:
        print("Unknown Domain")

else:
    print("Invalid Email")

#Q2:- Write a Python program to calculate delivery charges based on the package weight and express delivery option.

weight = float(input("Enter the weight: "))

express_delivery = True

if weight <= 0:
    print("Invalid weight")

elif weight <= 1:
    delivery_charge = 50

elif weight <= 5:
    delivery_charge = 100

elif weight <= 10:
    delivery_charge = 200

else:
    delivery_charge = 350

if weight > 0:

    if express_delivery == True:
        express_charge = 100
    else:
        express_charge = 0

    total_charge = delivery_charge + express_charge

    print("Delivery Charge:", delivery_charge)
    print("Express Charge:", express_charge)
    print("Total Charge:", total_charge)

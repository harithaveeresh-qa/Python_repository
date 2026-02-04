"""
age=13
if age<21:
    print("Candidate is not eligible for election partitipation")
else:
    print("Candidate is not eligible for election partitipation")


#WAP to find greatest of 3 numbers a=10,b=27,c=6.
a=10
b=27
c=6
if (a>b)and(a>c):
    print("a is greatest")
elif(b>c):
    print("b is greatest")
else:
    print("c is greatest")
     

#WAP to check whether 10 is divisible in both 2 and 4.

num =10
if (num%2==0)and(num%4==0):
    print("num is divible by 2 and 4")
elif num%2==0:
    print("num is divible by only 2 but not by 4")


# WAP to check whether 8 is divisible in either 3 or 4.
num =8
if (num%3==0)and(num%4==0):
    print("num is divible by 3 and 4")
elif num%3==0:
    print("num is divible by only 3 but not by 4")
elif num%4==0:
    print("num is divible by only 4 but not by 3")


#WAP to find given no is even or odd
a=65
if a%2 == 0:
    print(f"{a} is even")
else:
    print(f"{a} is odd")

#WAP to caliculate the electricity bill, fist 100 units no charges, next 100 - 5/- per unit, after 200 units - 10/- per unit

unit = int(input("\n Enter number of units  :    "))

if unit<=100:
    bill = 0
    print("No charges for first 100 units")
elif unit>100 and unit<=200:
    bill=(unit-100)*5
    print(f"For {unit} units the bills is : {bill}")
else:
    bill_s=(unit-200)*10
    bill_f=(100)*5
    final_bill= bill_f+bill_s
    print(f"total bill for {unit} units is  :   {final_bill}")
    
#wAP 

price=int(input("Enter bike price"))
if price>100000:
    
    print(f"road tax for {price} bike is :  15%")
elif price>50000 and price<=100000:
    print(f"road tax for {price} bike is :  10%")
elif price<=50000:
    print(f"road tax for {price} bike is :  5%")
    
#leap year
year = int(input("Enter a year"))
if year/4==0:
    print(f"{year} is leap year")
else:
    print(f"{year} is not leap year")
"""
#

day=int(input("Enter a number between 1 to 7"))
Month=int(input("Enter a number to find the month"))
if day<1 or day>7:
    print(f"Enered number {day} in invalid, please try again")
elif day==1:
    print(f"day is Sunday")
elif day==1:
    print(f"day is Monday")
elif day==1:
    print(f"day is Tueseday")
elif day==1:
    print(f"day is wednesday")
elif day==1:
    print(f"day is thursday")
elif day==1:
    print(f"day is Friday")
elif day==1:
    print(f"day is saturday")
if Month<1 and Month>12:
    print(f"Enered number {Month} in invalid, please try again")
if Month==1:
    print(f"{Month} is representing Jan")
if Month==2:
    print(f"{Month} is representing Feb")
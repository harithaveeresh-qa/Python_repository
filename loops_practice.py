"""for i in range(a):
    print("xyz")


# Exercise 1: Print first 10 natural numbers using while loop
i=1
while i<=10:
    print(i,end=" ")
    i+=1
print(" ")


# Exercise 2: Calculate sum of all numbers from 1 to a given number
n=int(input("Enter a number"))
sum=0
for i in range(1,n+1):
    sum=sum+i

    
print(f"sum of {n} numbers is   :   {sum}")

# Exercise 3: Print multiplication table of a given number
n=int(input("Enter a number"))
mul=1
for i in range(1,11):
    mul= n*i
    print(mul)



# Exercise 4: Display numbers from a list using a loop
num=[1,2,3,4,5,6]
for i in num:
    print(i)
"""
# Exercise 5: Count the total number of digits in a number
"""
n=int(input("Enter a number more"))
if n==0:
    print("Total number of digits is    : 1")
else:
    count=0
    n=abs(n)
    while n>0:
        n//=10
        count+=1
    print("Total number of digits is    : ",count)
"""

# Exercise 6: Print list in reverse order using a loop
"""
lst=[1,2,3,4,5,6,7,8]
lenth=len(lst)
print(f"lenth of the list is  : {lenth}")
for i in range(lenth-1,-1,-1):
    print(lst[i])
"""   
# Exercise 7: Display numbers from -10 to -1 using for loop
"""
for i in range(-10,0):
   print(i)
i=-10
while i<0:
    print(i)
    i+=1
# Exercise 8: Display a message “Done” after the successful execution of the for loop
for i in range(2):
    print(i)
print("Done")
"""
# Exercise 9: Display Fibonacci series up to 10 terms
#0,1,1,2,3,5,8,13,21

n=10
a,b=0,1
for i in range(n):
    print(a,end= " ")
    c=a+b
    a=b
    b=c
    
    
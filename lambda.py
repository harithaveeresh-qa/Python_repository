from functools import reduce
# WAP Using a lambda function with the reduce function
n=[1,2,3,4,5,6]
add=reduce(lambda x,y:x+y ,n)
print(add)
# WAP Using a lambda function with the map function
n=[1,2,3,4,5,6]
mul_two=list(map(lambda x: x*2 , n))
print(mul_two)
# WAP Using a lambda function in list comprehension
lst=[1,2,3,4]
lst1=list(map(lambda x:x**2,lst))
print(lst1)
print(lst)

# WAP Using lambda function for sorting
lst=[1,6,7,2,3,4]
lst1=sorted(lst,key=lambda x:x)
print(lst1)

# Exercise 1: Perform Basic List Operations
lst = [1,2,3,4.5,6,3.2]
lst.sort()
print(lst)  #[1, 2, 3, 3.2, 4.5, 6]
lst.reverse()
print(lst)  #[6, 4.5, 3.2, 3, 2, 1]
lst.append("apple")
print(lst)  #[6, 4.5, 3.2, 3, 2, 1, 'apple']
lst.pop(2)
print(lst) #[6, 4.5, 3, 2, 1, 'apple']
print("******************************************************************************")
lst.remove(2)
print("removed" ,lst) #removed [6, 4.5, 3, 1, 'apple']
lst1= lst.copy()
print(lst1)  #[6, 4.5, 3, 1, 'apple']

# Exercise 2: Perform List Manipulation
lst.append("apple")
print(lst)
lst.pop(2)
print(lst)

# Exercise 3: Sum and average of all numbers in a list
lst = [1,2,3,4.5,6,3.2]
total = 0
count = 0

for num in lst:
    total += num
    count += 1

average = total / count
abs_avg=total // count

print("Sum =", total)
print("Average =", average)
print(f"avg without desimals : {abs_avg} ")



# Exercise 4: Reverse a list
lst = [1,2,3,4.5,6,3.2]
lst.reverse()
print(f"Reversed list is : {lst}")

# Exercise 5: Turn every item of a list into its square
lst = [1,2,3,5,7]
sqr=[i**2 for i in lst]
print(f"list into its square : {sqr}")

# Exercise 6: Find Maximum and Minimum
lst = [1,2,3,5,7]
print("Maximum no in the list is : ",max(lst))
print("Min no in the list is : ",min(lst))
# Exercise 7: Count Occurrences
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
feq={}
for i in lst:
    if i in feq:
        feq[i]+=1
    else:
        feq[i]=1
print(feq)
# Exercise 8: Sort a list of numbers
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
lst.sort()
print("sorted list is : ",lst)
# Exercise 9: Create a copy of a list
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
lst1=lst.copy()
print("This is copied list : ",lst1)
# Exercise 10: Combine two lists
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
lst1=["Haritha","xuy"]
a=lst+lst1
print(a)

# Exercise 11: Remove empty strings from the list of strings
string_lst = [" ","Haritha"]
print(string_lst)
string_lst.remove(" ")
print(string_lst)
# Exercise 12: Remove Duplicates from list
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
unq=set(lst)
lst1=list(unq)
print(unq)
print(lst1)


# Exercise 13: Remove all occurrences of a specific item from a list
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
lst1= [i for i in lst if i!=7] 
print(lst1)

# Exercise 14: List Comprehension for Numbers
numbers = [x for x in range(1, 10)]
print(numbers)

# Exercise 15: Access Nested Lists
lst = [1,2,3,[4,5]]
print(lst[3][1])

# Exercise 16: Flatten Nested List
elements = [[1, 2], [3], [4, 5]]

flat_elements = [j for i in elements for j in i]
print(flat_elements)


# Exercise 17: Concatenate two lists index-wise

from itertools import zip_longest

lst1=[1,2,3,4]
lst2=[5,6,7,8]

res= [(a or 0)+(b or 0) for a,b in zip_longest(lst1,lst2)]
print(res)

# Exercise 18: Concatenate two lists in the following order
list1 = [1, 2, 3]
list2 = [4, 5, 6]

result = [x for pair in zip(list1, list2) for x in pair]
print(result)

# Exercise 19: Iterate both lists simultaneously

list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']

for x, y in zip(list1, list2):
    print(x, y)
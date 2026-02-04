# Exercise 1: Perform Basic Tuple Operations
tpl=(1,2,3,4,"Haritha",True)

no_elements_in_Tpl= len(tpl)
print("No of elements in tuple is : ",no_elements_in_Tpl)
print("using index: ",tpl[4])


# Exercise 2: Tuple Repetition
tpl=(1,2,3,4,"Haritha",True)
tp11=tpl*2
print(tp11)
# Exercise 3: Slicing Tuples
tpl=(1,2,3,4,"Haritha",True)
print("slicing a tuple: ",tpl[2:5])
# Exercise 5: Access Nested Tuples
tpl=(1,2,3,4,"Haritha",True,(7,5,8))
print(tpl[6][1])


# Exercise 6: Create a tuple with single item 50
tpl=(50,)
print(tpl)
# Exercise 7: Unpack the tuple into 4 variables

tpl=(1,2,3,4,"Haritha")
a,b,c,d,e=tpl
print(a)

# Exercise 8: Swap two tuples in Python
tpl1=(1,2,3,4,"Haritha")
tpl2=(58,7,"xys")
tpl3=tpl1
tpl1=tpl2
tpl2=tpl3
print(tpl1,tpl2)
# Exercise 9: Copy Specific Elements From Tuple
tpl1=(1,2,3,4,"Haritha")
a=tpl1[1:3]

print(a)
# Exercise 10: List to Tuple
lst = [1,2,3,5,7,6,1,2,4,3,5,2,7,7,7]
tpl=tuple(lst)
print(tpl)

# Exercise 11: Function Returning Tuple
# Exercise 12: Comparing Tuples
# Exercise 13: Removing Duplicates from Tuple
# Exercise 14: Filter Tuples
# Exercise 15: Map Tuples
# Exercise 16: Modify Tuple
# Exercise 17: Sort a tuple of tuples by 2nd item
# Exercise 18: Count Elements
# Exercise 19: Check if all items in the tuple are the same
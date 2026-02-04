# Exercise 1: Perform Basic Set Operations
st1={1,2,3,4,5}
st2={"apple","banana","mango"}
st2.add("grape")
print(st2)
st2.remove("banana")
print(st2)
st2.discard("mango")
print(st2)

# Exercise 2: Union of Sets
st1={1,2,3,4,5}
st2={"apple","banana","mango"}
union_set=st1 | st2
print(union_set)

# Exercise 3: Intersection of Sets
st1={1,2,3,4,5,"apple"}
st2={"apple","banana","mango"}
inter_set=st1 & st2
print(inter_set)

# Exercise 4: Difference of Sets
st1={1,2,3,4,5,"apple"}
st2={"apple","banana","mango"}
diff_set=st1 - st2
print(diff_set)


# Exercise 5: Symmetric Difference
st1={1,2,3,4,5,"apple"}
st2={"apple","banana","mango"}
a=st1.symmetric_difference(st2)
print(a)

# Exercise 6: Add a list of Elements to a Set
st1={1,2,3,4,5,"apple"}
lst=[6,7]
st1.update(lst)
print(st1)


# Exercise 7: Set Difference Update
st1={1,2,3,4,5}
st2={5,6,7,8,9}
st1.symmetric_difference_update(st2)
print(st1)


# Exercise 8: Remove Items From Set Simultaneously
st1={1,2,3,4,5}
st1.difference_update({2,3})
print(st1)

# Exercise 9: Check Subset
st1={1,2,3,4,5}
st2={2,3,6}
print(st2.issubset(st1))


# Exercise 10: Check Superset
st1={1,2,3,4,5}
st2={2,3}
print(st1.issuperset(st2))
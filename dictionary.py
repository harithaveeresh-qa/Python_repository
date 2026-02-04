# Exercise 1: Perform basic dictionary operations
dic={
    "Name":"Haritha",
    "Study":"MCA",
    "age": 36
}
dic.pop("age")
print(dic)
dic.update({"occ":"SE"})
print(dic)
print(dic["occ"])



# Exercise 2: Perform dictionary operations
print(dic.keys())
print(dic.values())
print(dic.items())
print(dic.get("age"))
print(dic.setdefault("aa"))
dic["xxy"]="qwr"
print(dic)

# Exercise 3: Dictionary from Lists
l1=[1,2,3,4]
l2=[4,5,6,7]
dic1={x:y for x,y in zip(l1,l2)}
print(dic1)
# Exercise 4: Clear Dictionary
#dic1.clear()
print(dic1)
# Exercise 5: Merge two Python dictionaries into one
dic1={
    "Name":"Haritha",
    "Study":"MCA",
    "age": 36
}
dic2 = {1: 4, 2: 5, 3: 6, 4: 7}
dic3={**dic1,**dic2}

print(dic3)
# Exercise 6: Count Character Frequencies
string1="haritha"
fre={}
for i in string1:
    if i in fre:
        fre[i]+=1
    else:
        fre[i]=1
print(fre)
# Exercise 7: Access Nested Dictionary
dic1={
    "Name":"Haritha",
    "Study":"MCA",
    "age": 36,
    "child":{
        1:"Aakrithin",
        "2":"Mirthvik"
        }
}
print(dic1["child"][1])

# Exercise 8: Print the value of key ‘history’ from nested dict
dic1={
    "Name":"Haritha",
    "Study":"MCA",
    "age": 36,
    "child":{
        1:"Aakrithin",
        "2":"Mirthvik"
        },
        "history":{
            "india":"**",
            "US":"!!"
        }

}
print(dic1["history"]["india"])
# Exercise 9: Modify Nested Dictionary
dic1["history"]["india"]="great"
print(dic1)
# Exercise 10: Initialize dictionary with default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
# Expected output:

# {'Kelly': {'designation': 'Developer', 'salary': 8000}, 'Emma': {'designation': 'Developer', 'salary': 8000}}
dic=dict.fromkeys(employees,defaults)
print(dic)
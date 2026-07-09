# ###dictionary and sets
# dict={
#     "Name":"Sahid Hasan",
#     "Address":"Dhaka",
#     "Study":"BSc in CSE",
#     "Roll":40,
#     "CGPA": 3.00,
#     12:15
# }
# dict["Name"]="SHR " #for changing value
# dict["Surname"]="SAHID" #for add mofe values in dictionaries
# # print(dict)



### Nasted Dictionaries

# student_int={
#     "name":" Md Sahid Hossain",
#     "subjects":{
#         "OS":14,
#         "SE":8,
#         "IT":7

#     }
# }
# # student_int["DBMS"]=13 #for add in main dictionaries
# # student_int["subjects"]["DBMS"]=13 # for add in a specific dictionaries
# # print(student_int) 
# # print(student_int["subjects"]["DBMS"]) #for find or print a particular value
# # print(student_int.keys()) # for print keys of the dictionary
# # print(student_int.values()) # for print values of keys
# # print(student_int.items())
# # pairs=list(student_int.items())
# # print(pairs[1])
# # print(student_int.get("subjects")) 
# student_int.update({"city":"Dehli"}) # for add new key or value
# student_int.update({"name":"Dehli"}) # it will change the name value cause dictionary doesn't support duplicate 
# print(student_int)


### Set in python
# set={1,2,3,3,"Hello","world","world",4}
# print(set)  # set always ignore duplicate values
# print(len(set))
# # empty_set=set() ## for taking any empty set you have to follow this steps
# # print(empty_set)

### set methods
# collection={"hi","his","hello","world"}
# # collection.add(2) # for adding any particular value or element
# # collection.add(1)
# # collection.add("make")
# # collection.remove(5) # for removing any particular value or element
# # collection.clear() # for clear total elements of the sets
# # collection.pop() # It will remove random value for str or starting value for number element of the set
# print(collection)

### union and intersection set
# set1={1,2 ,3 }
# set2={3,2,4,5}
# set=set1.union(set2)
# sets=set1.intersection(set2)
# print(set)
# print(sets)


## Practice 1
# dict={
#     "table":[("a piece of furniture","list of facts & figure")],
#     "cat":"a small animal"
# }
# print(dict)
# print(type("table"))

## practice 2
# set={"python","java","c++","python","java","javascript","c++","java","c"}
# print(set)
# print(len(set))

##practice 3
# subjects={
#     "chem":76,
#     "phy": 73,  #normal direction
#     "math":80
# }
# print(subjects)

# subjects={}
# subjects.update({"chem":90,"phy":74}) # 1 we can use both(1,2) method to add
# subjects["math"]=80 #2
# print(subjects)

## another way to solve problem 3 with taking input
# subjects={}
# x=int(input("Enter your Chemistry number: "))
# subjects.update({"chem":x})

# y=int(input("Enter your physics number: "))
# subjects.update({"phy":y})

# z=int(input("Enter your math number: "))
# subjects.update({"math":z})
# print(subjects)


### practice 4
value={9,9.0} # this is the wrong way to print these type of value in separate
print(value)

# we can solve this like
val={"9",9.0}
print(val)
# or like this
valu={
    ("float",9.0),
    ("int",9)
}
print(valu)
### taking or making list
#mark=[94.1,67,77.7,55,90]
#print(mark)
#student=["karan",90,17,"Dehli"]
#student[1]=93 #this is used for value change 
#print(student)

### slicing
#mark=[94.1,67,77.7,55,90]
#print(mark[-5:-1])

###list method
# mark=[94.1,67,77.7,55,90]
# #mark.append(69) ##for add value 
# mark.insert(2,69)
# mark.remove(67)
# #mark.sort() ## for sort values in accending order
# #mark.sort(reverse=True) ##We can also sort str value and that will sort by word which is came first
# print(mark)

###LIST reverse
#list=[2,4,1,6,9]
#list.reverse()
#list.insert(2,7) ## for add value in a particular index
#list.pop(3) ## for any particular index's value  remove
#list.remove(4) ## for any particular num or value remove
#print(list)

#### Tuple
##tuple methods
# tup=(1,4,1,2,3) ##when we will use single element we must use , end of the element (1,)
# print(tup)
# #print(type(tup))
# #print(tup[1:3])
# #print(tup.index(4)) ##search value in tup by using index
# print(tup.count(1))

##Practice 1
#list=["Bang Bang","Hello","Majnu"]
#print(list)
#print(type(list))

#movies=[]
#mov=input("Enter 1st Movie name: ")
#movies.append(mov)
#mov=input("Enter 2nd Movie name: ")
#movies.append(mov)
#mov=input("Enter 3rd Movie name: ")
#movies.append(mov)
#print("Here is my Favorite movies: ",movies)


##practice 2
#list1=[1,2,3,2,1]
#list1=[1,2,3,2]
#list2=list1.copy()
#list2.reverse()
#if(list2==list1):
  #  print("It is a palindome num.")
#else:
  #  print("It is not a palindome num.")


# ### practice 3
# grade=["A","B","D","A","C","A"]
# grade.sort(reverse=True)
# print(grade)
# print(grade.count("A"))

# Loops in python
### while loop this is works as , until a program succesfully execute or the operartion is completed it will continue the operation
# count=1
# while count<=5:
#     print("Sorry")
#     count+=1

# i=1
# while i<10:
#     print(i)
#     i+=1
# print("your operation is success")

# i=20
# while i>=1:
#     print(i)
#     i-=1

#practice 1
# i=1
# n=3
# while i<=10:
#     print(i*n)
#     i+=1

# practice 2
# nums=[1,4,5,20,25,26,30,90,99,100]
# idx=0
# while idx<=len(nums):
#     print(nums[idx])
#     idx+=1

# heros=["Ironman","Thor","Superman","Batman"]
# i=0
# while i<=len(heros):
#     d=heros[i]
#     print(d)
#     i+=1

# nums=(1,4,5,20,25,26,30,90,99,100)
# i = 0
# while i<len(nums):
#     print(nums[i])
#     i+=1

# nums=(1,4,5,20,25,26,30,90,99,100,25)
# x=25
# i = 0
# while i<len(nums):
#     if(nums[i]==x):
#         print("Num find at index-",i)
#     else:
#         print("not found")
#     i+=1

# nums=(1,4,5,20,25,26,30,90,99,100,25)
# x=25
# i = 0
# while i<len(nums):
#     if(nums[i]==x):
#         print("Num find at index-",i)
#         break ## it will break in a particular point wheere the expacted output is get
#     else:
#         print("not found")
#     i+=1


# i = 1
# while i<=20:
#     if(i%2 != 0): #for even num
#         i+=1
#         continue #its for the skip for a part and continue to the next process
#     print(i)
#     i+=1


# for loop in python
## its use for sequantial traversal
# tup=(1,2,3,4,5)
# for num in tup:
#     print(num)
# str="Sahid"
# for char in str:
#     print(char)

# tup=(1,2,3,4,5)
# for num in tup:
#     if(num==3):
#        print("found")
#        break
#     print(num)
# else:
#     print("End")
    
       
# str="Sahid"
# for char in str:
#     print(char)

# practice 3
# list=(1,4,5,7,12,34,90,99,100)
# for el in list:
#     print(el)

# list=(1,4,5,7,12,34,90,99,100,12)
# x=12
# idx=0
# for el in list:
#     if(el==12):
#         print("Num found at idx: ",idx)
#         break
#     idx+=1


##range
# list=range(10) #1
# for i in range(10):
#    print(i)

# for i in range(3,10):
#   print(i)
# for i in range(1,5,2):
#   print(i)

# practice 5
# n=int(input("Enter a num:"))
# for i in range(1,11):
#     print(i*n)

## pass statement
# for i in range(10):
#     pass #it will skip the operation and give null output
# print("there is nothing related to for loop")

# practice 6
# n=7

# sum=0
# for i in range(1,n+1):
#     sum+=i
#     print("Total sum=",sum)

# n=5
# sum=0
# i=1
# while i<=n:
#     sum+=i
#     i+=1
#     print(sum)

# practice 7
# n=5
# fact=1
# i=1
# while i<=5:
#     fact*=i
#     i+=1

# print(fact)


# n=5
# fact=1
# for i in range(1,n+1):

#     fact*=i

# print(fact)


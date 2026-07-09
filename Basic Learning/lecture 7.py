#file I/O in python
# f=open("demo.txt","r") #open and read the file
# # data= f.read()
# data=f.readline() #this is using for read line by line
# data2=f.readline()
# print(data)
# print(data2)
# f.close

#write file
#when you are trying to write a file the previous data will be removed and new will be given by you
# f=open("demo.txt","w") #for write only
# f=open("demo.txt","a") #for append values
# # f.write("I will learn Javascript from next week") # this is for overwrite or change the text
# # f.write("\nThen I will move to nodejs") #adding value
# f.write("\nAfter this maybe focus on java with DSA")
# f.close

##with syntax
# with open("demo.txt","r") as f:
#     data=f.read()
#     print(data)


## deleting file 
# import os
# os.remove("sample.txt")

# practice 1
# with open("practice.txt","w") as f:
#     f.write("Hi everyone\nI'm learning file I/O\n")
#     f.write("Using Java\nI like programming with Java")

# # practice 2
# with open("practice.txt","r") as f:
#     data=f.read()
#     new_data=data.replace("Java","Python")
#     print(new_data)
# with open("practice.txt","w") as f:
#     data=f.write(new_data)
    
# practice 3
# word="learning"
# with open("practice.txt","r")as f:
#     data=f.read()
#     if(data.find(word)!=-1):
#         print("Data Found")
#     else:
#         print("Not Found")

# practice 4
# def check_for_line():
#     word="learning"
#     data=True
#     line=1
#     with open("practice.txt","r")as f:
#         while data:
#             data=f.readline() 
#             if(word in data):
#                 print(line)
#                 return
#             line+=1
#     return -1
# print(check_for_line())


# practice5
count=0
with open("numbers","r")as f:
#     data=f.read()
#     # print(data)
#     #
#     # num=""
#     # for i in range(len(data)):
#     #     if(data[i]==","):
#     #         print(int(num))
#     #         num=""
#     #     else:
#     #         num+=data[i]
#     #

# with open("numbers.txt","r") as f:
    
    data=f.read()
    nums=data.split(",")
    for val in nums:
        if(int(val)%2==0):
            count+=1
print(count)
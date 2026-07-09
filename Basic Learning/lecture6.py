### Functions in python
# we decleare a function with def
# def cal_sum(a,b): # here a and b is parameters of function cal_sum
#     sum=a+b
#     print(sum)
#     return sum
# cal_sum(5,6) # this is called function call 
# cal_sum(11,18) # here the values are known as argument which move to parameter
# cal_sum(7,8)

# average of 3 num
# def cal_avg(a,b,c):
#     sum=a+b+c
#     avg=sum/3
#     print(avg)
#     return avg
# cal_avg(4,6,8)

# practice1
# to find the len using function
# heros=["thor",'ironman',"superman",'batman']
# def print_len(heros):
#     print(heros[2], end=" ")
#     print(heros[0], end="\n")
#     print(len(heros))
# print_len(heros)

# def print_len(list):
#     for item in list:
#         print(item,end=" ")
# print_len(heros)

# practice 2
# factorial of n 
# def cal_fact(n):
#     fact=1
#     for i in range(1,n+1):
#       fact*=i
#     print(fact)
# cal_fact(5)

# practice 3
# def usd_bdt(a,b):
#     usd=a*b
#     print(a,"USD=",usd,"BDT")
# usd_bdt(10,126)

# another way
# def converter(usd_val):
#     bdt_val=usd_val*127
#     print(usd_val,"USD=",bdt_val,"BDT")
# converter(20)



# Recursion (Loops and recursion is inter connected things)
# recursive function 
# def show(n):
#     if(n==0): #base case
#         return
#     print(n)
#     show(n-1)
# show(6)

# def fact(n):
#     if(n==1 or n==0):
#         return 1
#     return fact(n-1)*n
# print(fact(6))

# practice 1
# def sum(n):
#     if(n==0):
#         return 0
#     else:
#         return sum(n-1)+n
# print(sum(5))

# pratice 2
def print_list(list,idx=0):
    if(idx==len(list)):
        return 
    print(list[idx])
    print_list(list,idx+1)

fruits=["mango","Lichi","Banana","sweet"]

print_list(fruits)
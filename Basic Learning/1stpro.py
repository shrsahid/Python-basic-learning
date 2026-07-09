print("Hello World ")
print("Hi Sahid is here,", "For start learning Python Programming Language")

###For any kind math you should use just print  and give the valuses into the first braket

###As like
print(50+20)
print(12.5-3.19)
print(12*2,12/3)

#Taking variables and values
name="Md Sahid Hossain"
study="BSc in CSE"

#when you are using string values you have to use open close codations(single code or dubble or tripple code)

age=23

#name,study,age use as variables(these are also known as identifiers), and others are values

#for print those variable's value
# print(name)
# print(study)
# print(age)
print(name,study,age)

#In an other way
print("My name is: ",name)
print("I'm studying: ",study)
print("I'm",age,"years old")

#Moving values from a variable's to another
name2="SHR"
study2=study
age2=age #you must have print everything otherwise it wont't show in output
print("My name is: ",name2)
print("I'm studying: ",study2)
print("I'm",age2,"years old")

#if we want to know the types of values(str,int or float) 
print(type(name),type(age))

#there are 5 data type in python(integer,string,float,boolean,none)

#arithmetic operation
a=6
b=3
sum=(a+b,a-b,a*b,a/b,a%b,a**b)
print(sum)

#relational operation
x=56
y=34
print(a==b)
print(a!=b)
print(a>=b)
print(a<=b)

#Assignment operators
num=10
num+=20 #its like num= num+20
print(num)

#Logical Operator
c=40
d=20
print(not c>d) #this condition is true but the ans will come false for using not logical operator
print(not d>c) #

print((c==d) and (c>d)) # when both condition is true ,the ans will true otherwise false
print((c<d) or (c!=d))

#type casting
v=int("3") #"3" its a string , for convert string to int ,we use use int before "3"
w=12.7
print(v+w)

#taking input
#input("What the purpose: ")
#name=input("Enter your name: ")
#Email=input("Enter your Email: ")       here are some code
#pas=input("Enter your pass: ")
#print("Welcome",name,"you are successfully login")

val1=int(input("Enter a Value:"))
val2=int(input("Enter 2nd Value:"))
sum=val1*val2
print("Total sum: ",sum)

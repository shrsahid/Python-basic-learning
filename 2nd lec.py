###Making new line by using escape tag (\n for new line and \t for tab space) 
#str1="This is python.\nI'm tring to learn it now."
#str2="\nThis is python.\tI'm tring to learn it now."
#print(str1,str2)

### For making two string or value together
#str1="Sa"
#str2="hid"
##print(str1+str2)
#final_str= str1+str2
#print(final_str)

### For know or find or calculate leanght of string
#a="Sahid"
#b="shr"
#c=b+" "+a
#len1=len(a),len(b)
#print(c)
#print(len1)
#print(len(c))

### Find or know Indexing
# str="SHR Sahid"
# ch=str[1],str[7]
# print(str[2],str[6])

###Slicing ( devide in a different part )
#str="My Name"
##print(str[3:8]) #fisrt one will be include but last one is not , for print last element of str you have to use index+1
#print(str[3:len(str)])

###using negative index
#print(str[-3:-1])

### Functions of string
#str="hi, My name is Sahid and I'm learning python."
#print(str.endswith("hon."))
#print(str.capitalize(),str.replace("S","s"))
#print(str.find("a"))
#print(str.replace("i","I"))
#print(str.count("i"))

#### practice 1
#name=input("User First name: ")
#len1=len(name)
#print(len1)

#### practice 2
#str="I spent all my $ in $ market and that $ haven't give me any return."
#print(str.count("$"))


### Conditional Statement
#light="blue"
#if(light=="red"):
  #  print("Stop Driving")
#elif(light=="Yellow"):
 #   print("Look and move slowly")
#elif(light=="green"):
#    print("Go")
#elif(light!="color"):
    #print("Syntax is error")
#else:
   # print("Light is broken")


#### practice 3
#mark=int(input("Enter Students Num: "))
#if(90<=mark):
   # grade="A plus"
#elif(90>mark>=80):
   # grade="A grade"
#elif(80>mark>=70):
   # grade="B grade"
#elif(70>mark>=40):
  #  grade="D grade"
#else:
   # grade=" Fail"
#print("The student get",grade)


#### practice 4
#num=int(input("Enter the num: "))
#if(num%2==0):
 #   print("This is an Even num.")
#else:
   # print("This is an odd num.")

#### practice 5
#num1=int(input("Enter 1st num: "))
#num2=int(input("Enter 1st num: "))
#num3=int(input("Enter 1st num: "))
#if(num1>num2 and num1>num3):
  #  print("Num1 is largest")
#elif(num2>num3):
 #   print("Num2 is largest")
#else:
#    print("Num3 is largest")

####practice 6

#x=int(input("Enter the num: "))
#if(x%7==0):
  #  print("Its Multiplied")
#else:
  #  print("Its not multiolied")


    ###Home work
    #1 Find largest num from given 4 element

#### home work solving
num1=int(input("Enter 1st num: "))
num2=int(input("Enter 2st num: "))
num3=int(input("Enter 3st num: "))
num4=int(input("Enter 4st num: "))

if(num1>num2 and num1>num3 and num1>num4):
    print("Num1 is largest")
elif(num2>num3 and num2>num4):
    print("num2 is largest")
elif(num3>num4):
    print("num3 is largest")
else:
    print("Num4 is largest")
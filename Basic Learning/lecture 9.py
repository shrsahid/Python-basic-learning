# # oop del key (to delete )
# class Student:
#     def __init__(self,name):
#         self.name=name
# s1=Student("Sahid")
# s2=Student("SHR")
# print(s1.name,s2.name)
# del s1.name
# print(s1.name,s2.name)

# class Student:
#     def __init__(self,name):
#         self.name=name
# s1=Student("Sahid")
# print(s1.name)
# del s1.name
# print(s1.name)

# private attribute and methods
# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no=acc_no
#         self.__acc_pass=acc_pass  #for private the password
# acc1=Account("34535","Asjkoef")
# print(acc1.acc_no)
# print(acc1.acc_pass())

# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no=acc_no
#         self.__acc_pass=acc_pass
#     def reset_pass(self):
#         print(self.__acc_pass)
# acc1=Account("34535","Asjkoef")
# print(acc1.acc_no)
# print(acc1.reset_pass())

# class Person:
#     __name="unknown"
#     def __hello(self):
#         print("Hello Person !")
#     def welcome(self):
#         self.__hello()
# p1=Person()
# print(p1.welcome())


#inheritance
# single inheritance
# class Car:
#     color="Black"
#     @staticmethod
#     def start():
#         print("Car started")
#     def stop():
#         print("Car Stopped")
# class ToyotaCar(Car):
#     def __init__(self,name):
#         self.name=name
# car1=ToyotaCar("Forturner")
# car2=ToyotaCar("Prius")
# # print(car1.name,car2.name)
# # print(car1.start())
# print(car1.color)


# multi inheritance
# class Car:
#     @staticmethod
#     def start():
#         print("Car started")
#     @staticmethod
#     def stop():
#         print("Car Stopped")
# class ToyotaCar(Car):
#     def __init__(self,brand):
#         self.brand=brand
# class Forturner(ToyotaCar):
#     def __init__(self,type):
#         self.type=type
# car1=Forturner("Disel")
# car1.start()


# Multiple Inheritance
# class A:
#     var="Welcome to class A"
# class B:
#     var2="Welcome to class B"
# class C(A,B):
#     var3="Welcome to class C"
# c1=C()
# print(c1.var3)
# print(c1.var)
# print(c1.var2)


# Super method
# class Car:
#     def __init__(self,type):
#         self.type=type
#     @staticmethod
#     def start():
#         print("Car started")
#     @staticmethod
#     def stop():
#         print("Car Stopped")
# class ToyotaCar(Car):
#     def __init__(self,name,type):
#         super().__init__(type)
#         self.name=name
#         super().stop()
# car1=ToyotaCar("Prius","Electric")
# print(car1.type)


# #class methods
# # class Person:
# #     name="Unknown"
# #     def ChangeName(self,name):
# #         Person.name=name
# # p1=Person()
# # p1.ChangeName("Sahid")
# # print(Person.name)
# # print(p1.name)

# class Person:
#     name="Unknown"
#     def ChangeName(self,name):
#         self.__class__.name=name
# p1=Person()
# p1.ChangeName("Sahid")
# print(Person.name)
# print(p1.name)  ##normally 

# class Person:
#     name="Unknown"
#     # def ChangeName(self,name):
#     #     Person.name=name
#     @classmethod
#     def ChangeName(self,name):
#         self.name=name
# p1=Person()
# p1.ChangeName("Sahid")
# print(Person.name)
# print(p1.name)
        
# class Student:
#     def __init__(self,phy,chem,math):
#         self.phy=phy 
#         self.chem=chem
#         self.math=math
#         self.percen=str((self.phy + self.chem + self.math)/3)+"%"
# stu1=Student(98,97,96)
# print(stu1.percen)

# class Student:
#     def __init__(self,phy,chem,math):
#         self.phy=phy 
#         self.chem=chem
#         self.math=math
#         self.percen=str((self.phy + self.chem + self.math)/3)+"%"
#     def calcPercen(self):
#         self.percen=str((self.phy + self.chem + self.math)/3)+"%"

# stu1=Student(98,97,96)
# print(stu1.percen)

# stu1.phy=92
# print(stu1.phy)
# stu1.calcPercen()
# print(stu1.percen)

# property
# class Student:
#     def __init__(self,phy,chem,math):
#         self.phy=phy 
#         self.chem=chem
#         self.math=math

#     @property
#     def percen(self):
#         return str((self.phy + self.chem + self.math)/3)+"%"

# stu1=Student(98,97,96)
# print(stu1.percen)

# stu1.phy=92
# print(stu1.phy)
# print(stu1.percen)


# Polymorphism
# operator overloading
# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def showNumber(self):
#         print(self.real,"i+",self.img,"j")
# num1= Complex(1,3)
# num1.showNumber()

# num2=Complex(2,4)
# print(num2.showNumber())

# add of dunder function
# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def showNumber(self):
#         print(self.real,"i+",self.img,"j")
#     def add(self,obj):
#         newReal=self.real + obj.real
#         newImg=self.img + obj.img
#         return Complex(newReal,newImg)

# num1= Complex(1,3)
# num1.showNumber()

# num2=Complex(2,4)
# num2.showNumber()

# num3=num1.add(num2)
# num3.showNumber()

# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def showNumber(self):
#         print(self.real,"i+",self.img,"j")
#     def __add__(self,obj):
#         newReal=self.real + obj.real
#         newImg=self.img + obj.img
#         return Complex(newReal,newImg)

# num1= Complex(1,3)
# num1.showNumber()

# num2=Complex(2,4)
# num2.showNumber()

# num3=num1+num2
# num3.showNumber()


# subtraction of complex number
# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def showNumber(self):
#         print(self.real,"i+",self.img,"j")
#     def __sub__(self,obj):
#         newReal=self.real - obj.real
#         newImg=self.img - obj.img
#         return Complex(newReal,newImg)

# num1= Complex(1,3)
# num1.showNumber()

# num2=Complex(2,4)
# num2.showNumber()

# num3=num1-num2
# num3.showNumber()


##practice 1
# class Circle:
#     def __init__(self,radius):
#         self.radius= radius
#     def area(self):
#         return (22/7) * self.radius **2
#     def perimeter(self):
#         return 2* (22/7)*self.radius
# c1=Circle(21)
# print(c1.area())
# print(c1.perimeter())


# practice2
# class Employee:
#     def __init__(self,role,dept,salary):
#         self.role=role
#         self.dept=dept
#         self.salary = salary
#     def showDetails(self):
#         print("Role: ",self.role)
#         print("Dept: ",self.dept)
#         print("Salary: ",self.salary)
# e1=Employee("Engineer","CSE","100000")
# e1.showDetails()

# practicce3
# class Employee:
#     def __init__(self,role,dept,salary):
#         self.role=role
#         self.dept=dept
#         self.salary = salary
#     def showDetails(self):
#         print("Role: ",self.role)
#         print("Dept: ",self.dept)
#         print("Salary: ",self.salary)
# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         super().__init__("Developer","Web","120000")
# eng1=Engineer("Sahid",23)
# print(eng1.name,eng1.age)
# eng1.showDetails()

# practice4
# class Order:
#     def __init__(self,items,price):
#         self.items=items
#         self.price=price

#     def __gt__(self,odr2):
#         return self.price > odr2.price
    
# ord1=Order("Chips",25)
# ord2=Order("Potato",15)
# print(ord1>ord2)
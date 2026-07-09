# OOP (Object Oriented Programming)
# class Student:
#     name="Sahid"
# s1=Student()
# print(s1.name)

# class Car:
#     color="Black"
#     Brand="BMW"
# car1=Car()
# print(car1.color)
# print(car1.Brand)

# constructor
# class Student:
#     def __init__(self,fullname):
#         self.name=fullname
#         print("Adding a new Name:")
# s1=Student("Sahid")
# print(s1.name)
# s2=Student("SHR")
# print(s2.name)


# class and instance attribute 

# class Student:
#     college_name=("Apna College")
#     def __init__(self,name,marks):
#          self.name=name
#          self.marks=marks
#     def welcome(self):
#         print("Welcome ",self.name)
#     def get_marks(self):
#         return self.marks
# s1=Student("Sahid" , 87)
# s1.welcome()
# print("you get ",s1.get_marks())

# practice 1
# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def get_avg(self):
#         sum=0
#         for val in self.marks:
#             sum+=val
#         print("Hi",self.name,"Your avg marks is-",sum/3)
# s1=Student("Jahid",[95,93,94])
# s1.get_avg()


# Static Method (Its also known as decorator) 

# abstruction
# class car():
#     def __init__(self):
#         self.acc=False
#         self.clutch=False
#         self.brk=False
#     def start(self):
#         self.acc=True
#         self.clutch=True
#         print("Car Started")
# car1=car()
# car1.start()
        

# Encupsulation
# class Account():
#     def __init__(self,bala,acc):
#         self.balance=bala
#         self.account_no=acc
#     # debit method
#     def debit(self,amount):
#         self.balance-=amount
#         print("USD",amount,"is debited from yuor account")
#         print("Total Balance after debited",self.get_balance())

#     def credit(self,amount):
#         self.balance+=amount
#         print("USD",amount,"is credit from yuor account")
#         print("Total Balance after credit",self.get_balance())
#     def get_balance(self):
#         return self.balance
    
# acc1=Account(10000,132113)
# acc1.credit(5000)
# acc1.debit(3300)
# acc1.credit(50000)
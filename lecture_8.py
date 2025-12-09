# OOP in python : To map the real world scenarion, we started usung objet incode
# this is colled object orientented programming

# #This is a class
# name = "karan"
# class Student:

#     #default constrocrs
#     def __init__(self):
#         pass 

#     #parametere constructors
#     def __init__ (self, name, marks):
#         self.name = name 
#         self.marks = marks
#         print("adding new student in Databse..")
   

# #this is a object ot all data coled attributes
# s1 = Student("karan", 87)
# print(s1.name, s1.marks) #karan

# s2 = Student("arjun", 78)
# print(s2.name, s2.marks)


# class Car:
#     color ="blue"
#     brand = "mercedes"

# car1 = Car()
# print(car1.color)
# print(car1.brand)

# Class & Instance Attributes : any data is colled Attributes
  #Methods are function tha belong to object.
# class Student:
#     collage_name = "ABC Collage"   # class variable

#     def __init__(self, name, marks):   # constructor
#         self.name = name
#         self.marks = marks
  
#     def welcome(self):   # instance method
#         print(f"Welcome {self.name}, your marks are {self.marks}.")
#         print(f"You are studying at {Student.collage_name}")

# # object creation
# s1 = Student("Karan", 78)
# # s1.welcome()


# class Sudent:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         print("Hi", self.name, "You avg score is:", sum/3)

#         s1 = Student("tony stark", [99, 98, 97])
#         s1.get_avg()

# class Car:    #Abstraction Method
#     def __init__(self):
#         self.acc =False
#         self.brk = False
#         self.clutch = False

#     def start(self):
#         self.clutch=True
#         self.acc=True
#         print("Car Started..")

# car1 = Car()
# car1.start()

# Qs 1 :- Create Account clas with 2 attributes-ballance & account no.
#  Create a methods for debit, credit & printing the balance 
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

        #debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("total balance= ", self.get_balance())

        #credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "wa creadited" )
        print("total balance= ", self.get_balance())

        def get_balance(self):
            return self.balance

acc1 = Account(10000,12345)
acc1.debit(1000)
acc1.credit(500)
acc1.credit+(40000)
   
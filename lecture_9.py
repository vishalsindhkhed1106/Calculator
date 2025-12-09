    # del method


# class Student:
#     def __init__(self,name):
#         self.name=name

# s1 = Student("Shradha") 
# print(s1.name)
# del s1.name
# print(s1.name)


#             #private attributets and methods

# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no=acc_no
#         self.__acc_pass = acc_pass

#         def reset_pass(self):
#             print(self.__acc_pass)

# acc1=Account("12345","abcde")

# print(acc1.acc_no)
# print(acc1.reset_pass())

                             #Inheritence

# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stoped..")

# class ToyotaCar(Car):
#     def __init__(self, name):
#         self.name = name

# car1=ToyotaCar("Fortuner")
# car2=ToyotaCar("prius")
# print(car1.stop())
        
                   #Super Method
# class Car:
#     def __init__(self, type):
#         self. type = type

#         @staticmethod
#         def start():
#             print("Car Started..")

#             @staticmethod
#             def stop():
#                 print("Car Stopped")

#                 class ToyotaCar(Car):
#                     def __init__(self, name, type):
#                         super().__init__(type)
#                         self.name=name
#                         super()


#                         car1 = ToyotaCar("Legender","Diseal")
#                         print(car1.type)

                               #class method

# class Person:
#     name = "anonumous"

# #     # def changeName(obj,name):
# #     #     self.__class__.name = "Rahul"


# # @classmethod
# # def changeName(cls, name):
# #             cls.name=name

# # p1 = Person()
# # p1.changeName("rahul kumar")
# # print(p1.name)
# # print(Person.name)

#                    #Proprty decoratore

# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math

#     @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math) / 3) + "%"


# stu1 = Student(98, 97, 99)
# print(stu1.percentage)

# stu1.phy = 86
# print(stu1.percentage)

#                      #Polimorphism Operator Overloading
# class Complax:
#     def __init__(self, real, img):
#         self.real = real
#         self.img=img

#     def showNumber(self):
#         print(self.real,"i",self.img,"j")

#     def __add__(self,num2):
#         newReal=self.real+num2.real
#         newImg=self.real.img +num2.img
#         return Complex(newReal, newImg)
    
#     def __sub__(self, num2):
#         newReal=self.real-num2.real
#         newImg=self.img-num2.img
#         return Complax(newReal, newImg)

#     num1 = Complax(1,3) 
#     num1.showNumber()


#     num2 = Complax(4,6)
#     num2.showNumber()



#     Qs1 
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return (22/7) * self.radius ** 2

#     def perimeter(self):
#         return 2 * (22/7) * self.radius


# c1 = Circle(21)
# print("Area:", c1.area())
# print("Perimeter:", c1.perimeter())
 

#  Q2:

# class Employee:
#     def __init__(self, role, dept, salary):
#         self.role = role
#         self.dept = dept
#         self.salary = salary

#     def showDetails(self):
#         print("Role:", self.role)
#         print("Dept:", self.dept)
#         print("Salary:", self.salary)


# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "IT", 75000)


# # create object
# engg1 = Engineer("Elon Musk", 34)
# engg1.showDetails()
# print("Name:", engg1.name)
# print("Age:", engg1.age)

#  Q3

class Order:
    def __init__(self, items, price):
        self.items = items
        self.price = price

        def __gt__(self, odr2):
            return self.price > odr2.price
        
        odr1 = Order("Chips", 30)
        odr2 = Order("chaha", 10)
        
        print(odr1 > odr2)
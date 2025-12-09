#  #function defination 
# def calc_sum(a, b): #parameters
#     return a + b

# sum = calc_sum(1, 2) #function call; arguments
# print(sum)

# def print_hello():
#     print("hello")

# output = print_hello()
# print(output) #none

#average of 3 numbers

# def calc_avg(a, b, c):
#     sum = a + b + c
#     avg = sum / 3
#     print(avg)
#     return avg
# calc_avg(87,60,50)

# build in function in python

# print("solapur","Maharashra" , end=" $") #sep = " "
# print("India") #end = "\n"
# len()(function) 
# def len(
#         __obj: Sized,
#     ) -> int

# type()
# range()

# user defined function
# ser-defined functions → आपण स्वतः define करून वापरतो.

# default parameters
# Default Parameter म्हणजे काय?

# जेव्हा आपण function define करताना एखाद्या parameter ला default value देतो, तेव्हा function कॉल करताना जर त्या parameter साठी value दिली नाही, तर ती default value वापरली जाते.


# def greet(name="मित्रा"):
#     print("नमस्कार", name)

# greet()           # value दिलेली नाही → default वापरतो
# greet("विषाल")    # value दिली → तीच वापरतो


#wap to print the length of a list.(list is the parameter)

# cities = ["pune","solapur","Nashik","Banglore", "Maisore","Mumbai","Amdabad","Belgavi"]
# places = ["Shanivarvada","shidhheshvsrMandir","HariharFort","DevelepedCity","Aramne","DreemCity","Gujrat","TravelingPlace"]

# def print_len(list):
#     print(len(list))

# def print_list(list):
#     for item in list:
#         print(item, end=" ")

# print_list(cities)
# print()
# print_list(places)
# print()
# wap to print element of a list in a single line.(list is the parameter)
# def cal_fact(a):
#     fact=1
#     for i in range(1, a+1):
#         fact *= i
#     print(fact)

# cal_fact(5)


# WAP to find the factorial of n.(n is the parameter)
# def converter(usd_val):
#     print(usd_val, "USD =", inr_val, "INR")

# converter(73)

# WAP to convert USD TO INR
# def fact(n):
#     if(n == 1 or n == 0):
#         return 1
#     return fact(n-1) * n
# print(fact(6))

#recursive function
# Recursive Function म्हणजे काय?

#Recursive Function म्हणजे असं function जे स्वतःलाच पुन्हा कॉल करतं.

#मोठं problem लहान लहान भागांत विभागून सोडवण्यासाठी recursion वापरतात. 
# def show(n):
#     if(n == 0):
#         return     #All Content Colled Bade Case
#     print(n)
#     show(n-1)

# show(5)

#write a recursive function to caculate the sum of first natural numbers
# def calc_sum(n):
#     if(N ==0):
#         return 0
#     return calc_sum(10)
# print(sum)

# write a recursive function to print elements in a list 
# Hint : use lish & index as paramiters

# def print_list(list, idx=0):
#     if(idx == len(list)):
#         return
#     print(list(idx))
#     print_list(list, id+1)

#     fruits = ["mango","apple","banana","chikku"]

#     print_list(fruits)

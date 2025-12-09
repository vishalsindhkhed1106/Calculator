# File I/O in python 
# python can be used to perform opations on a file. (read & write data)

# Types of all Files
#  1. Text Files :.txt, . docx,.log etc.
#  2. Binory Files :.mp4,.mov,.png,.jpg etc.
# File I/O म्हणजे काय?

# I/O म्हणजे Input / Output (इनपुट / आउटपुट).

# File I/O म्हणजे फाईलमधून डेटा वाचणे (Input) आणि फाईलमध्ये डेटा लिहिणे (Output).

# Python मध्ये हे काम करण्यासाठी open() function वापरतो.

# f = open("demo.txt", "r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

# f = open("demo.txt", "r")
# data = f.read()
# print(data)

# line1 = f.read()
# print(data)

# line2 = f.readline()
# print(line2)

# f.close()
# f = open("demo.txt", "a")

# f.write("Then I'll move to ReactJS")

# f.close()
# f = open("sample.txt", "a")
# f.close()

# f = ("demo.txt", "r+")
# f.write("abc")
# f.close()

# with open("demo.txt", "r") as f:
#     data = f.read()
#     print(data)

# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data)

#     with open("demo.txt","w") as f:
#          f.write("new data")

# import os
# os. remove("sample.text")

#Create a new file "practice.txt" using python.add the folllowing data in it:
# Hii everyone
# we are learning File I/O
# using Java.
# l like programming in java
# with open("practice.txt","w") as f:
#     f.write("hi everyone\nwe are leaning File I/O\n")
#     f.write("using java.\nI like programming in Java.")



 #WAF that replace all occurrencess of "java"with "python" in above file.
# def check_for_world():
#     world = "xlearning"
#     with open("practice.txt", "r") as f:
#         data = f.read()
# #         if(data.find(word) !=-1):
# #             print("Found")
# #         else:
# #             print("not found")



# #Search if the world "leaning" exist in the file or not.
# with open("practice.txt","w") as f:
#     f.write("Hi eveyone\nw are learning File I/0\n")
#     f.write("using Java.\nI like programming i Java.")

# with open("practice.txt","r") as f:
#     data = f.read()

    # new_data = data.replace("Java", "Python")
    # print(new_data)

    # with open("practice.txt","w") as f:
    #     f.write(new_data)

# def ckheck_for_word():
#     word = "xlearning"
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if(data.find(word) != -1):
#             print("Found")
#         else:
#             print("not found")

# WAP to find in which line of the file does the world "learning" occurs first
# print -1 if world not found.

# def check_for_line():
#     word = "learning"
#     data = True
#     line_no = 1
#     with open("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_no)
#             line_no += 1


# From a file contaning numbers sepreted by comma, print the count of even numbers

data = "10,20,30"
num = ""

for i in range(len(data)):
    if data[i] == ",":
        print(int(num))
        num = ""
    else:
        num += data[i]

# print last number (if any remains)
if num:
    print(int(num))

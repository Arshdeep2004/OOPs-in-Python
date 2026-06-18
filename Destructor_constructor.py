# Python OOP → Constructors, Destructors, and Object Lifecycle

# # DESTRUCTOR
# import time
# class Student:
#     #constructor __init__() runs automatically
#     def __init__(self,name):
#         print("Inside Constructor")
#         self.name=name
#     def display(self):
#         print("The name is",self.name)
#     def __del__(self):      # After the program finishes, Python destroys the object s1 
#         print("Inside Destructor")
#         print("Destructor Deployed")
# s1=Student("Arshdeep")                  #Object s1 is created.
# s1.display()

# print("Program Running......")
# time.sleep(5)
# print("Program Ending....")
# # __del__() execution timing is not guaranteed across all Python implementations. In Python it often runs when the object is deleted or the program ends, but you should not rely on it for critical cleanup tasks such as files or database connections. For those, using with statements (context managers) is generally safer.

#OOPS- OBJECT ORIENTED PROGRAMING
# Python OOP → Classes, Objects, Constructors, Methods, Attributes, and Basic Applications
# 6 PILLARS IN OOPS===========================================================
# 1. Classes
# 2. Objects 
# 3. Abstraction 
# 4. Encapsulation 
# 5. Inheritance
# 6. Polymorphism

# class Employee:
#     age=25  # properties or attributes
#     def display(self):   #function in class is called method 

#         #we have to write self 
#         print("Displayint Text")
# e1=Employee()     # e1 is a object that call the class employee 
# e2=Employee()        
# e3=Employee() 
# print(e1.age)  
# print(e2.age)
# print(e3.age)  

# e1.display()
# e2.display()


# class Employee:
#     def __init__(self,name,age,email="Riya@gmail.com"):   #construtor
#         self.name=name
#         self.age=age
#         self.email=email

# e1=Employee("Siya",20,"siya@gmail.com")             #object
# e2=Employee("Jiya",30,"jiya@gmail.com")
# print(e1.age)
# print(e2.email)  
# e3=Employee("Riya",50,"Jiya@gmail.com") #and if give value in both constructor and in object then the first priority will be given to the object 
# print(e3.email)      
# del e3        # used to delete the object
# print(e3.name)



# class Vehicle_rental:
#     def __init__(self,brand,rent_perday):
#         self.brand=brand
#         self.rent_perday=rent_perday
#     def calculate(self,days) :
#        return 5

# vehicle1=Vehicle_rental("Swift",2000)
# vehicle2=Vehicle_rental("socrpio",5000)
# # days=int(input("Enter number of days:"))
# # brand=input("Enter brand Name: ")
# print(vehicle1.calculate(5))



# class display:
#       def c__init__(self, name):
#         self.name=name 
#         def greet(self):
#             print("My name is", self.name)
# c1 = display("Arshu")
# c1.greet()




#calculator---------------------------------------------------------------------
# class calculator:
#     def add(self,a,b):
#         return a+b
#     def sububstract(self,a,b):
#         return a-b
#     def multiply(self,a,b):
#         return a*b
# calc= calculator()
# print(calc.add(5,6))
# print(calc.sububstract(4,3))
# print(calc.multiply(6,9))    


        
   
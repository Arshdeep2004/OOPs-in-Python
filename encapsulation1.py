# Python Object-Oriented Programming (OOP) → Encapsulation and Access Modifiers (Public/Private)



# class Employee:
#     #Constructor
#     def __init__(self,name,salary):
#         #public data members
#         self.name=name
#         #private data members
#         self.__salary=salary
# #creating object of a class
# emp=Employee('Arsh',10000)

# #accessing private data members
# print('salary:', emp.__salary)

# This code will raise an error because we are trying to access a private data member outside the class
        
# We can access private member from outside of a class using the folloeing two approaches
# 1. by creating public method to access private nembers
# 2. Use name mangling

#1.
#By creating public method=====================================================
# class Employee:
#     #Constructor
#     def __init__(self,name,salary):
#         #public data members
#         self.name=name
#         #private data members
#         self.__salary=salary

#         #public instance method
#     def show(self):
#         #private members are accesible from a class
#         print("Name:", self.name, "salary:" ,self.__salary)

# # creating object of a class
# emp=Employee('Arsh',10000)
# # calling public method of the class
# emp.show()

#2.
#Name Mangling===========================================================
# _classname__datamember
# class Employee:
#     #Constructor
#     def __init__(self,name,salary):
#         #public data members
#         self.name=name
#         #private data members
#         self.__salary=salary
# # creating object of a class
# emp=Employee('Arsh',10000)
# print("Name:", emp.name)
# #direct access to private member using name mangling
# print("salary:", emp._Employee__salary)



# ATM MACHINE
# class Atm:
#     def __init__(self,currentBalance):
#         self.__currentBalance=currentBalance
 
#     def deposit_amount(self,amount):
#         self.amount=amount
#         self.__currentBalance+= amount
#         print("Balance after deposite:",self.__currentBalance)
     
#     def withraw(self,amount):
#         if amount <= self.__currentBalance:
#          self.__currentBalance-=amount
#          print("Balance after withdraw:",self.__currentBalance)
#         else:
#           print("Insufficient Balance")

# a1=Atm(5000)

# while True:
#     print("1.Check Balance")
#     print("2.Deposit")
#     print("3.withdraw")
#     print("4.Exit")

#     choice=int(input("Enter Choice:"))
#     if(choice==1):
#         print("Balance:",a1._Atm__currentBalance)
        

#     elif(choice==2):
#         amount=int(input("Enter the amount you want to deposit: ")) 
#         a1.deposit_amount(amount)
#     elif(choice==3):
#         withraw_amount=int(input("Enter The amount you want to Withraw: ")) 
#         a1.withraw(withraw_amount) 
#     elif(choice==4):
#         print("THANK YOU ")
#         break
#     else:
#         print("Invalid Choice")

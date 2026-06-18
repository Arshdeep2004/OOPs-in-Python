#POLYMORPHYSIM
# Polymorphism means "one interface, many forms."

#Over Loading-----------------------------------------------
# class Animal:
#     def dispalyInfo(self,name=' '):
#         print("The name is",name)
# a1=Animal()
# a1.dispalyInfo()
# a1.dispalyInfo("Tommy")

#Over Ridding--------------------------------------------------
# class Animal:
#     def dispalyInfo(self,name=' '):
#         print("The name is",name)
# class Dog(Animal):
#     def dispalyInfo(self):
#         print("This is a dog class")
# d1=Dog()
# d1.dispalyInfo()

# inheritance+polymorphysim---------------------------------------------
# Using super() to call the parent class method.
# class Animal:
#     def dispalyInfo(self,name=' '):
#         print("The name is",name)
# class Dog(Animal):
#     def dispalyInfo(self):
#         super().dispalyInfo("Petter")
#         print("This is a dog class")
# d1=Dog()
# d1.dispalyInfo()



# class EmployeeSalary:
#     def __init__(self,days,salary):
#         self.days=days
#         self.salary=salary
#     def CalculateSalary(self):
#         salary=1000*self.days
#         print("Monthly salary of Employee:",salary)


# class Freelancing(EmployeeSalary):
#     def __init__(self, days, salary):
#         super().__init__(days, salary)

#     def CalculateSalary(self):
#         super().CalculateSalary()
#         print("Employee's earning by Freelancing ", self.salary )

# class TotalIncome(Freelancing):
#             def __init__(self,days,salary):
#                 super().__init__(days,salary)
#             def DisplayIncome(self):
#                      print("Total Income:",self.salary+(1000*self.days))

# # s1=EmployeeSalary(30,0)
# # s1.CalculateSalary()

# # s2=Freelancing(30,1000)
# # s2.CalculateSalary()

# s3= TotalIncome(30,10000)
# s3.CalculateSalary()
# s3.DisplayIncome()

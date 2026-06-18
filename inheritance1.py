#INHERITANCE
# Python OOP → Inheritance (Multilevel Inheritance with super())

# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def display(self):
#         print("The name is",self.name)
# class Dog(Animal):
#     def __init__(self,name,breed):
#         super().__init__(name)
#         self.breed=breed
#     def Sound(self):
#             self.breed="greman shephard"
#             print (self.name,"barks") 
# class Mammal(Dog):
#     def __init__(self, name,breed,age):
#           super().__init__(name,breed)   
#           self.age=age
#     def Show(self):
#          print(self.name,"belongs to",self.breed,"breed")
# class Child(Mammal):
#      def Printtext(self):
#          print(self.name,"belongs to",self.breed,"breed","and having age",self.age)       
                            
# # d1=Dog("peter")
# # d1.display     
# # d1.sound()
# # m1=Mammal("peter","German shephard")
# #m1.show()


# c1=Child("peter","Greman Shephard",6)
# c1.Printtext()
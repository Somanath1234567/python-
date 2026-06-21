#Create a base class Animal with a method sound(). Create a derived class Dog that 
# overrides the sound() method. Demonstrate method overriding.

# class Animal:
#     def sound(self):
#         print("Animal sound")
# class Dog(Animal):
#     def sound(self):
#         super().sound()
#         print("dog sound barking")
# d=Dog()
# d.sound()

# Create class A with method show(). Create class B(A) that overrides show()
#  and also calls the parent method using super().

# class A:
#     def show(self):
#         print("I am letter A")
# class B(A):
#     def show(self):
#         super().show()
#         print("I am letter B")
        
# obj=B()
# obj.show()

# • Create multi-level inheritance with classes A → B → C, each having a
#  method display() printing the class name. Create object of C and call display(), 
# showing method resolution.
# class A:
#     def display1(self):
#         print("hey I am A")
# class B(A):
#     def display2(self):
#         super().display1()
#         print("hey I am B")
# class C(B):
#     def display3(self):
#         super().display2()
#         print("hey I am C")
# obj=C()
# obj.display3()

#Implement hierarchical inheritance using a base class Vehicle and 
# two child classes Car and Bike, each defining a method wheels().
# class Vehicle:
#     def wheels(self):
#         print("I am vehile ")
# class car(Vehicle):
#     def wheels(self):
#         super().wheels()
#         print("I am car,I have 4 wheels")
# class Bike(Vehicle):
#     def wheels(self):
#         super().wheels()
#         print("I am Bike,I have 2 wheels")
# o=Bike()
# o1=car()
# o.wheels()
# o1.wheels()

#Create class Employee with an instance method salary(). Create class Manager(Employee) 
# that overrides salary() and adds an incentive. Demonstrate both outputs.
# class Employee():
#     def __init__(self,base_salary):
#         self.base_salary=base_salary
#     def display(self):
#         print("A Employee salary is base salary",self.base_salary)
# class Manager(Employee):
#     def __init__(self, base_salary,incentive):
#         super().__init__(base_salary)
#         self.incentive=incentive
#     def display(self):
#         total_salary=self.base_salary+self.incentive
#         print("the employee total salary is",total_salary)
# obj=Manager(1000,2000)
# obj1=Employee(20000)
# obj.display()
# obj1.display()
#Create class University with a class variable and a class method. Inherit 
# it into class College and access the parent’s class variable from the child class.

# class University:
#     university_name="JNTU university"
#     @classmethod
#     def show_university(cls):
#         print("univeristyname",cls.university_name)
#     @staticmethod
#     def change_university(new_name):
#         University.university_name=new_name
# class college(University):
#     def display(self):
#         print("college name",college.university_name)
# c=college()
# c.display()
# print("call by main class")
# c.show_university()
# print("After a univeristy name")
# c.change_university("KPHB")
# c.show_university()

#Create class MathOps with a static method add(a, b). 
# Create class AdvancedOps(MathOps) and use the static method without overriding it.

# class MathOps:
#     @staticmethod
#     def sum(a,b):
#         return a+b
# class AdvancedOps(MathOps):
#     pass
# result=AdvancedOps()
# print("sum of two number is:",result.sum(26,89))

# class father:
#     def skills(self):
#         print("father good at making cooking")
# class mother:
#     def skills(self):
#         print("mother good at making planting tree")
# class child(father,mother):
#        pass
# obj=child()
# obj.skills()
# print(child.__mro__)

#Create class Person with a constructor __init__(name). Create class Student(Person)
#  with constructor __init__(name, roll). Use super() to call the parent constructor.

# class person:
#     def __init__(self,name):
#         self.name=name
# class student(person):
#     def __init__(self, name,roll):
#         super().__init__(name)
#         self.roll=roll
#     def dispaly(self):
#         print("my name is",self.name)
#         print("my roll number",self.roll)
# obj=student("somu",23)
# obj.dispaly()
        

# # # # class Animal:
# # # #     def sound(self):
# # # #         print("Animal make sound")
# # # # class dog(Animal):
# # # #     def sound(self):
# # # #         print("dog make sound")
# # # # a=Animal()
# # # # b=dog()
# # # # a.sound()
# # # # b.sound()

# # # # class A:
# # # #     def show(self):
# # # #         print("priting the A value")
# # # # class B(A):
# # # #     def show(self):
# # # #         super().show()
# # # #         print("Priting the B value")
# # # # obj=B()
# # # # obj.show()

# # # #Create multi-level inheritance with classes A → B → C, each having a method display() 
# # # # printing the class name. Create object of C and call display(), showing method resolution.
# # # class A:
# # #     def __init__(self):
# # #         print("A is printing")
# # # class B(A):
# # #     def display(self):
# # #         #super().__init__()
# # #         print("B is printing")
# # #         #super().display()
# # # class C(B):
# # #     def display(self):
# # #         super().display()
# # #         print("c is display")
# # #         #super().display()
# # # obj=C()
# # # obj.display()

# # # Base class
# # class Vehicle:
# #     def __init__(self):
# #         print("This is a vehicle")

# # # Child class 1
# # class Car(Vehicle):
# #     def wheels(self):
# #         print("Car has 4 wheels")

# # # Child class 2
# # class Bike(Vehicle):
# #     def wheels(self):
# #         print("Bike has 2 wheels")

# # # Demonstration
# # c = Car()
# # b = Bike()

# # #c.show()
# # c.wheels()

# # #b.show()
# # b.wheels()

# # Base class
# class Employee:
#     def __init__(self, base_salary):
#         self.base_salary = base_salary

#     def salary(self):
#         print("Employee Salary:", self.base_salary)

# # Derived class
# class Manager(Employee):
#     def __init__(self, base_salary, incentive):
#         super().__init__(base_salary)
#         self.incentive = incentive

#     def salary(self):   # Overriding
#         total_salary = self.base_salary + self.incentive
#         print("Manager Salary:", total_salary)

# # Demonstration
# #emp = Employee(30000)
# mgr = Manager(30000, 10000)

# #emp.salary()   # Base class method
# mgr.salary()   # Overridden method


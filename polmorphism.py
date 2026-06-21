#Q3. Create a Vector class that supports:
# •
# + operator → add coordinates
# •
# == operator → compare equality Show how operator overloading gives natural polymorphism to user-defined
# class vetor:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def __add__(self, o2):
#         return self.a+o2.a,self.b+o2.b
#     def __eq__(self, o2):
#         return self.a==o2.a and self.b==o2.b
#     def __str__(self):
#         return f"{self.a},{self.b}"
# v1=vetor(2,3)
# v2=vetor(6,8)
# v3=vetor(5,6)
# v4=vetor(8,9)
# v5=vetor(5,6)
# l=[v1,v2,v3,v4,v5]
# for i in l:
#     print(i+i)
#     print(i==i)
        
#Create a class Animal with make_sound() and derived classes Dog, Cat, Cow that override it.
#  Demonstrate polymorphism 
# by iterating over a list of different animal objects and calling make_sound().

# class Animal:
#     def make_sound(self):
#         print("animal make sound")
# class Dog(Animal):
#     def make_sound(self):
#         print("dog make the sound like: do do do")
# class cat(Animal):
#     def make_sound(self):
#         print("Cat make the sound like: ca ca ca")
# class cow(Animal):
#     def make_sound(self):
#         print("Cow make the sound like: co co coc ")
# d=Dog()
# c=cat()
# co=cow()
# l=[d,c,co]
# for i in l:
#     i.make_sound()

#Q2. Write a function operate(device) that calls device.start(). 
# Pass in objects of Car, Computer, and WashingMachine — all of 
# which define a start() method, but share no inheritance relationship.
#  Show that Python’s polymorphism works through behavior, not type.

# class car:
#     def start(self):
#         print("i am is a car")
# class computer:
#     def start(self):
#         print("I am is a computer")
# class washingmachine:
#     def start(self):
#         print("I am is a washingmachine")
# def operate(device):
#     device.start()
# c=car()
# pc=computer()
# wm=washingmachine()
# l=[c,pc,wm]
# for i in l:
#     operate(i)

#Q4. Create a base class Transport with move() and 
# derived classes Bus and Bike that override it but also call the parent implementation using super().
#  Show the combination of reuse + custom behavior.

# class Transport:
#     def move(self):
#         print("Transport is moving vehlice")
# class Bus(Transport):
#     def move(self):
#         super().move()
#         print("this is a Bus transport vehlice")
# class Bike(Transport):
#     def move(self):
#         super().move()
#         print("This is a Bike transpeort vehilce")
# obj=Bike()
# obj1=Bus()
# l=[obj,obj1]
# for i in l:
#     i.move()

# class payment:
#     def process(self,amount):
#         print("process payment is",amount)
# class creditcardoayebt(payment):
#     def process(self, amount,cardtype):
#         print("process amount:",amount,"through",cardtype)
# obj=creditcardoayebt()
# obj.process(5000,"visa")


# class bs:
#     def logic(self):
#         print("sorting using bublle sort")
# class ms:
#     def logic(self):
#         print("sorting using merge sort")
# class qs:
#     def logic(self):
#         print("sorting using qurit sort")
# class sorted:
#     def __init__(self,strength):
#         self.strength=strength
#     def change(self,new_strength):
#         self.strength=new_strength
#     def sort(self):
#         self.strength.logic()
# bs1=bs()
# ms1=ms()
# qs1=qs()
# l=[bs1,ms1,qs1]
# obj=sorted(bs1)
# for i in l:
#     obj.sort()
#     obj.change(i)

# class account:
#     def withdraw(self,amount):
#         print("withdraw amount",amount,"from amount")
# class savingaccount(account):
#     def withdraw(self,amount):
#         print("withdrae amount",amount,"from amount")
# class premiumsavingaccount(savingaccount):
#     def withdraw(self, amount):
#         print("premium savings Account processing")
#         super().withdraw(amount)
#         print("premuim benefits applied")
# acc=account()
# sav=savingaccount()
# prem=premiumsavingaccount()
# l=[acc,sav,prem]
# for i in l:
#     i.withdraw(5000)
#     print()

# class circle:
#     def draw(self):
#         print("drawing the circle")
# class rectangle:
#     def draw(self):
#         print("drawing the recangle")
# class sqaure:
#     def draw(self):
#         print("drawing the square")
# class car:
#     def draw(self):
#         print("drawing the car")
# def draw(shahpe):
#     shahpe.draw()
# c=circle()
# r=rectangle()
# s=sqaure()
# car1=car()
# l=[c,r,s,car1]
# for i in l:
#     i.draw()

# class UPI:
#     def pay(self):
#         print("payment is a using UPI")
# class card:
#     def pay(self):
#         print("payment is a using card")
# class cash:
#     def pay(self):
#         print("payment is a using by cash")
# def payment(payamount):
#     payamount.pay()
# u=UPI()
# c=card()
# a=cash()
# l=[u,c,a]
# for i in l:
#     payment(i)
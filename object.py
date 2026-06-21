# class Mathops:
#     @staticmethod
#     def even(number):
#         return number%2==0
# print(Mathops.even(14))
# p1=Mathops()
# print(p1.even(15))

# class car:
#     wheel=4
#     def __init__(self,milege):
#         self.milege=milege
#     @classmethod
#     def change_milege(cls,cwheel):
#         cls.wheel=cwheel
#     def display(self):
#         print("number of wheel:",car.wheel)
#         print("milege of car:",self.milege)
# print("before change")
# p1=car(12)
# p1.display()
# print("after change")
# p2=car(13)
# p2.change_milege(45)
# p2.display()

# class temperature:
#     def __init__(self,celsicus):
#         self.celsicus=celsicus
#     @staticmethod
#     def to_fahrenheit(celsicus):
#         return (celsicus*9/5)*32
#     def show_conversion(self):
#         print("celsicus of tmperature:",self.celsicus)
#         print("total calculated value is:",self.to_fahrenheit(self.celsicus))
# p1=temperature(12)
# p1.show_conversion()

# class employee:
#     bonus_rate=0.1
#     def __init__(self,name,base_salary):
#         self.name=name
#         self.base_salary=base_salary
#     def final_salary(self):
#         return self.base_salary+(self.base_salary*employee.bonus_rate)
#     @classmethod
#     def update_bonus(cls,bouns):
#         cls.bonus_rate=bouns
#     @staticmethod
#     def is_valid_salary(base_salary):
#         return base_salary>0
# p1=employee("dinglee",2500)
# print(p1.final_salary(),p1.is_valid_salary(p1.base_salary)) 
# print("after changeing ")
# p1.update_bonus(0.2)
# print(p1.final_salary())  


# class course:
#     total_student=0
#     def __init__(self,student):
#         self.student=student
#     def enroll(self):
#         course.total_student+=1
#     @classmethod
#     def show_total(cls):
#         print(cls.total_student)
#     @staticmethod
#     def is_eligible(age):
#         return age>18
# p1=course("king")
# p2=course("donglee")
# p1.enroll()
# p2.enroll()
# course.show_total()
# for i in [p1,p2]:
#     print(i.student)
#     print(i.is_eligible(45))

# class bank_account:
#     bank_name="hsbs"
#     def depoit(self,amount):
#         self.amount=amount
#     @classmethod
#     def change_bankname(cls,new_bankname):
#         cls.bank_name=new_bankname
#     @staticmethod
#     def validate_amount(amount):
#         return amount>0
# p1=bank_account()
# p1.depoit(1200)
# print(p1.bank_name)
# p1.change_bankname("king")
# print(p1.bank_name)
# print(p1.validate_amount(1200))

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         return self.marks>40
# p1=student("gandu",54)
# p2=student("lanja",20)
# p3=student("suli",96)
# p4=student("sex",19)
# for i in [p1,p2,p3,p4]:
#     if i.is_passed():
#         print(i.name,"is passed")
#     else:
#         print(i.name,"is failed")

# class employee:
#     company_name="CVCORP"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_company(cls,new_name):
#         cls.company_name=new_name
#     def display(self):
#         print(self.name)
#         print(employee.company_name)
# p1=employee("somanath")
# p2=employee("hari")
# p1.display()
# p2.display()
# print("after change company")
# p2.change_company("HCL")
# p1.display()
# p2.display()

# class A:
#     def __init(self,a):
#         self.a=a
#         self.l=[1,2,3,4,5]
#     def __str__(self):
#         return f"object of A with a={self.a}"
#     def __repr__(self):
#         return f"{self.a}"
#     def __call__(self,x):
#         print(self.a+x)
#     def __contains__(self, x):
#         return self.a in x

    


        

        

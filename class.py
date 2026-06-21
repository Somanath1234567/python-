# class person:
#     total_person=0
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display(self):
#         self.total_person+=1
#         print("hi my name is",self.name,"my is age",self.age)
# obj1=person("somu",23)
# obj2=person("king",42)
# obj1.display()
# obj2.display()

# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display(self):
#         print("my name is:",self.name,"my age:",self.age)
#     @staticmethod
#     def adult(age):
#         return age>=18
# p=person("somu",23)
# print(p.adult(23))
# p.display()


# class student:
#     institute="CVCORP"
#     def __init__(self,name,age,marks):
#         self.name=name
#         self.age=age
#         self.marks=marks
#     def display(self):
#         print(self.name,self.age)
#     def percentage(self):
#         total=100
#         print((self.marks/total)*100)
#     def descrition(self):
#         print(student.institute,self.name)
# p1=student("somanath",23,86)
# p2=student("donglee",45,45)
# p3=student("good",75,12)
# for i in [p1,p2,p3]:
#     i.display()
#     i.percentage()
#     i.descrition()


# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def pass_it(self):
#         return self.marks>40
# p=student("king",56)
# p1=student("Donglee",12)
# if p.pass_it():
#     print(p.name,"his passed")
# else:
#     print(p.name,"his failue")
# if p1.pass_it():
#     print(p.name,"his passed")
# else:
#     print(p.name,"his faliure")


       
# class employee:
#     company_name="cvcorp"
#     def __init__(self,name,experience):
#         self.name=name
#         self.experience=experience
#     @classmethod
#     def change_name(cls,new_name):
#         cls.company_name=new_name
#     def display(self):
#         print("name of company:" ,self.name,"company name:",employee.company_name,"experien of man",self.experience)
# p1=employee("somu",2)
# p1.display()
# p1.change_name("HCL")
# p1.display()

        

w=int(input("enter the body weight:"))
h=int(input("enter the height:"))
h=h/100
square=h*h
k=w/square
print("The BMI of person is:","%.1f"%k)
if k>24:
    print("overweight")
else:
    print("you weight is very good")
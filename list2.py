# Write a program to create a list by taking input from the user and print the list.
try:
    l=list(map(int,input("enter the value:").split()))
    print(l)
except ValueError:
    print("please enter the value error.")
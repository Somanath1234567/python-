# 'a=int(input("enter first number:"))
# b=int(input("enter last umber"))
# c=0
# for i in range(a,b+1):
#     fc=0
#     for j in range(1,i+1):
#         if i%j==0:
#             fc+=1
#     if fc==2:
#         c+=1
#         #print(i,end=" ")
#         if c%2==0:
#             print(i,end=" ")
# n=int(input("enter a number:"))
# c=0
# for i in range(1,100):
#     fc=0
    
#     for j in range(1,i+1):
#         if i%j==0:
#             fc+=1
#             #c+=1
#     if fc==2:
#         c+=1
#         print(i,end=",")
#         if n==c:
#             break
# n=int(input())
# fc=0
# for i in range(1,n+1):
#     if n%2==0:
#         fc+=1
#     print(fc)
# if fc==1:
#     print("prime")
# else:
#     print("not prime")
# n=int(input("enter a number:"))
# c=0
# for i in range(5,n*5):
#     if i%5==0:
#         print(i)
#         c+=1
#         if i%2==1:
#             i+=1
#             print(i)
#         else:
#             i+=2
#             print(i)

#             if c==n:
#                 break
n=143
while n>0:
    r=n%10
    print(r)
    n=n//10
                 



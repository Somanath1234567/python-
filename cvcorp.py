# def fun(a,b,op):
#     if (op=="+"):
#         return a+b
#     elif (op=="-"):
#         return a-b
#     elif (op=="*"):
#         return a*b
#     elif (op=="/"):
#         return a/b
#     else:
#         return "wrong operation"
# a,b=map(int,input("enter 2 value:").split())
# op=input("enter the operation(+,-,/,*):")
# print(fun(a,b,op))

#print("a={ },b={ },c={ },d={ }".format(a=1,b=1,c=2,d=3))
# a, b, c, d = 1, 2, 3, 4
# print(f"a={a}, b={b}, c={c}, d={d}")
#print(chr("A"))
#print(ord(65))
n=int(input("enter a value:"))
for i in range(1,n+1):
    if i%2==0:
        print(i,end=" ")
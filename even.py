n=int(input("enterr a count"))
c=0
for i in range(1,n*5):
    if i%2==0:
        c+=1
        if n<c:
            print(i,end=", ")
# class A:
#     def __init__(self):
#         self.c=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.c>=n:
#             raise StopIteration
#         self.c+=1
#         return self.c
# n=int(input("enter a value:"))
# obj=A()
# for i in obj:
#     print(i)

# class A:
#     def __init__(self):
#         self.c=0
#     def __ iter__(self):
#         return self
#     def __next__(self):
#         if self.c>=n:
#             raise StopIteration
#         self.c+=1
#         if self.c%2==0:
#             return self.c
#         else:
#             self.c+=1
#             return self.c
        
# n=int(input("enter a value:"))
# obj=A()
# for i in obj:
#     print(i)

# l=[1,4,3,5,2]
# m=0
# def fun(l):
#     for i in l:
#         if m<i:
#             m=i
#         yield m

# for i in fun(l):
#     print(i)


# class A:
#     def __init__(self):
#         self.c=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.c>=n:
#             raise StopIteration
#         self.c+=1
#         if self.c%2==0:
#             return self.c
#         else:
#             self.c+=1
#             return self.c
# n=int(input("enter end even number:"))
# obj=A()
# for i in obj:
#     print(i)

# class A:
#     def __init__(self):
#         self.c=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.c>=n:
#             raise StopIteration
#         self.c+=1
#         if self.c%2==1:
#             return self.c
#         else:
#             self.c+=1
#             return self.c
# n=int(input("enter a end Value:"))
# odd=A()
# for i in odd:
#     print(i)

# class A:
#     def __init__(self,text):
#         self.text=text
#         self.index=len(text)-1
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index < 0:
#             raise StopIteration
#         rev=self.text[self.index]
#         self.index-=1
#         return rev
# p=input("enter a string:")
# rev_string=A(p)
# for i in rev_string:
#     print(i,end=" ")

# class A:
#     def __init__(self,text):
#         self.text=text
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index >=len(self.text):
#             raise StopIteration
#         result=(self.index,self.text[self.index])
#         self.index+=1
#         return result
# k=[10,20,30,40]
# obj=A(k)
# for i in obj:
#     print(i)

# def digit(n):
#     if n==0:
#         yield 0
#     while n>0:
#         yield n%10
#         n//=10
# #l=("123456789")
# for i in  digit(1234):
#     print(i,end=" ")


# def sum1(n):
#     total=0
    
#     for i in n:
#         total+=i
#         yield total
# l=[1,2,3,4,5]
# for i in sum1(l):
#     print(i)

# def vol(n):
#     vowels=["u","i","a","e","o","A","E","I","O","U"]
#     for i in n:
#         if i in vowels:
#             yield i
# l=input("enter the name:")
# for i in vol(l):
#     print(i)

# class WordIterator:
#     def __init__(self, sentence):
#         self.words = sentence.split()   # split into words
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.words):
#             raise StopIteration
#         word = self.words[self.index]
#         self.index += 1
#         return word
# # Usage
# s = "Python is very powerful"

# for w in WordIterator(s):
#     print(w)


# class EvenIndexIterator:
#     def __init__(self, text):
#         self.text = text
#         self.index = 0   # start from index 0 (even)

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.text):
#             raise StopIteration
#         ch = self.text[self.index]
#         self.index += 2   # move to next even index
#         return ch
# # Usage
# s = "python"

# for ch in EvenIndexIterator(s):
#     print(ch, end=" ")

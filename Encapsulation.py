#1. Create a BankAccount class that stores:
# • account number
# • balance (should not be directly modifiable)
# You must:
# 1. Make the balance attribute inaccessible from outside.
# 2. Provide functions to deposit/withdraw that validate the amount.
# 3. Prevent withdrawal if balance becomes negative.
# 4. Show what happens if someone tries to modify balance directly and why
# encapsulation prevents it.


#  class BankAccount:
#     def __init__(self,account_number,balance):
#         self.account_number=account_number
#         self.__balance=balance
#     def deposit(self,amount):
#         if amount>0:
#             self.__balance+=amount
#             print("amount deposit:",self.__balance)
#         else:
#             print("invalid deposit amount")
#     def withdraw(self,amount):
#         if amount<=0:
#             print("Insaficat withdraw")
#         elif amount>self.__balance:
#             print("Insaficat balance")
#         else:
#             self.__balance-=amount
#             print("withdraw amount is:",amount)
#     def get_balance(self):
#         return self.__balance
# acc=BankAccount("123456",5000)
# print("account number",acc.account_number)
# print("balance in account",acc.get_balance())
# acc.deposit(2000)
# print("deposit number is:",acc.get_balance())
# acc.withdraw(3000)
# print("wothdraw amountis:",acc.get_balance())

# 2. Design a Student class where marks:
# • should always be between 0 and 100
# • should never be set directly
# Enable updating marks only through a controlled method that performs range
# checks.
# Demonstrate:
# • trying to assign marks manually
# • why encapsulation protects invalid states




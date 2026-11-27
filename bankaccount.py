class __init__:
    def account(acct_no,acct_type,acct_name,balance):
        self.acct_no
        self.acct_type
        self.balance
        self.acct_name
    def deposit(self,balance):
        deposit+=self.balance
    def withdraw(self,balance):
        if amount<self.balance:
            print("insufficient balance:")
        else:
            withdraw-=self.balance          
acct_no=int(input("enter the account number:"))
acct_name=input("enter the account holder:")
acct_type=input("enter the account type:")
balance=float(input("enter the balance:"))  
deposit=float(input("enter deposit amount:"))
s=deposit+balance
print("balance:",s)
withdraw=float(input("enter the withdraw amount:"))
u=s - withdraw
print("withdraw",u)

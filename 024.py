
class BankAccount:
    def set_account_details(self,name,account_no,balance=5000):
        self.__name=name
        self.__account_no=account_no
        self.__balance=balance
    
    def show(self):
        print(self.__name,self.__account_no,self.__balance)
        
    def deposite(self,amount):
        if amount>0:
            self.__balance+=amount
            print("Amount Deposited")
        else:
            print("Invalid Deposite amount")
            
    def withdrawal(self,amount):
        if amount<=0:
            print("Invalid withdrawl amount")
        elif amount>self.__balance:
            print("Insufficient Balance")
        else:
            self.__balance=self.__balance-amount
            print("Withdrawal Success")

b = BankAccount()
b.set_account_details("Ajay",1001001,10000)
print("before deposite")
b.show()
b.deposite(5000)
print("after deposite")
b.show()
b.withdrawal(3000)
print("after withdrawal")
b.show()

"""

before deposite
Ajay 1001001 10000
Amount Deposited
after deposite
Ajay 1001001 15000
Withdrawal Success
after withdrawal
Ajay 1001001 12000

"""

        
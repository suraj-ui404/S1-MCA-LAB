class Bank:
   
   def __init__(self,acc_no,name,acc_type,balance):
      self.acc_no=acc_no
      self.name=name
      self.acc_type=acc_type
      self.balance=balance
   def deposit(self,amount):
      self.balance+=amount
      print("Amount deposited:",amount)
      print("current Balance:",self.balance)
   def withdraw(self,amount):
      if amount<=self.balance:
         print("Amount withdrawn:",amount)
         print("Current balance:",self.balance)
      else:
         print("Insufficient balance")
   def display(self):
      print("Account Details")
      print("Accoun number:",self.acc_no)
      print("Account type:",self.acc_type)
      print("Balance:",self.balance)

b=Bank(1001,"anu","savings",5000)
b.display()
b.deposit(2000)
b.withdraw(1000)
            

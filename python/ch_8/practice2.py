
class Account :
    def __init__(self ,bal ,acc):
        self.balance = bal
        self.account_no = acc
        
    
    #Debit
    
    def debit(self, amount):
        self.balance -=amount
        print("Rs.",amount,"Was debited")
        print("total balance =",self.get_balance())
        
        
    #Credit
    def credit(self, amount):
        self.balance +=amount
        print("Rs.",amount,"Was credit")
        print("total balance =",self.get_balance())
        
    
    def get_balance(self):
        return self.balance
    

acc1 = Account(1000,13236344)
acc1.debit(100)
acc1.credit(10000)
acc1.debit(200)
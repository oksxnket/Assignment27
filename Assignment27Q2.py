class BankAccount:
    #class Variable
    ROI = 10.5
    
    #instaance variabl
    def __init__(self, Name, Amount):
        self.Name = Name
        self.Amount = Amount

        
    #instance method
    def Display(self):
        print("\nAccount Holder :", self.Name)
        print("Current Balance :", self.Amount)



    def Deposit(self):
        Ret = int(input("Enter amount to deposit : "))
        self.Amount = self.Amount + Ret
        print("Amount deposited.")


    def Withdraw(self):
        Ret1= int(input("Enter amount to withdraw : "))

        if Ret1 <= self.Amount:
            self.Amount = self.Amount - Ret1
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")


    def CalculateInterest(self):
        Interest = (self.Amount * BankAccount.ROI) / 100
        return Interest

obj1 = BankAccount("Sanket", 5000)
obj2 = BankAccount("Rahul", 10000)

obj1.Display()
obj1.Deposit()
obj1.Withdraw()
obj1.Display()
print("Interest :", obj1.CalculateInterest())


obj2.Display()
obj2.Deposit()
obj2.Withdraw()
obj2.Display()
print("Interest :", obj2.CalculateInterest())
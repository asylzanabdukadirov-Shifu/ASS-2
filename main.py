from collections import deque

class Banksystem:
    def __init__(self,username,balance):
        self.username = username
        self.balance = balance

class Main:

    def __init__(self):
        self.accounts = []
        self.history = []
        self.billqueue = deque()
        self.accountRequests = deque()
    def addAccount(self):
        username = input("Please enter your username: ")
        balance = int(input("Please enter your balance: "))
        acc=Banksystem(username,balance)
        self.accounts.append(acc)
        print("Account created successfully")

    def showAccounts(self):
        for acc in self.accounts:
            print(acc.username)

    def searchAccount(self):
        x= input("Please enter your username: ")
        for acc in self.accounts:
            if acc.username == x:
                print(f"yes we found {acc.username} ")

    def deposit(self):
        q = input("Please enter your username: ")
        z = int(input("Please enter money to your balance: "))
        for acc in self.accounts:
           if acc.username == q:
            acc.balance = acc.balance + z
            print(f"yes we found {acc.username} and added {z} dollars")
            self.history.append(f"{acc.username} added {z} dollars")


    def withdraw(self):
        q = input("Please enter your username: ")
        w = int(input("Please enter money to withdraw: "))
        for acc in self.accounts:
            if acc.username == q:
                if acc.balance>w:
                    acc.balance = acc.balance - w
                    print (f"now you have {acc.balance} dollars")
                    self.history.append(f"{acc.username} withdrawn {w} dollars")

    def showlast(self):
        print (f"last transaction , {self.history[-1]}")
        return

    def delete (self):
        removed = self.history.pop()
        print(f"Removed:{removed}")

    def addBill(self):
        bill = input("Enter bill name: ")
        self.billqueue.append(bill)
        print(f"Added: {bill}")

    def processBill(self):
        if self.billqueue:
            bill = self.billqueue.popleft()
            print(f"Processing: {bill}")

    def showBills(self):
        for bill in self.billqueue:
            print(bill)

    acc1 = Banksystem("Ali", 150000)
    acc2 = Banksystem("Sara", 220000)
    acc3 = Banksystem("John", 100000)
    accounts_array = [acc1, acc2, acc3]
    for acc in accounts_array:
        print(acc.username, acc.balance)



app = Main()
while True:
    print("1 - Add account")
    print("2 - Show accounts")
    print("3 - search account")
    print("4 - Deposit")
    print("5 - Withdraw")
    print("6 - Show last transaction")
    print("7 - Delete")
    print("8 - addBill")
    print("9 - process bill")
    print("10 - show bills")

    choice = input("Choose: ")

    if choice == "1":
        app.addAccount()
    elif choice == "2":
        app.showAccounts()
    elif choice == "3":
        app.searchAccount()
    elif choice == "4":
        app.deposit()
    elif choice == "5":
        app.withdraw()
    elif choice == "6":
        app.showlast()
    elif choice == "7":
        app.delete()
    elif choice == "8":
        app.addBill()
    elif choice == "9":
        app.processBill()
    elif choice == "10":
        app.showBills()
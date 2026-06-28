import os
from pathlib import Path
import pickle

FILE_NAME="accounts.data"

class Account:
    def __init__(self):
        self.accNo=0
        self.name=""
        self.type_account=""
        self.amount=0.0

    def createAccount(self):
        self.accNo=int(input("Enter the account no: "))
        self.name=input("Enter account holder name: ")
        self.amount=float(input("Enter opening balance: "))
        self.type_account=input("Enter account type: ")
        print("\nAccount Created!\n")

    def showAccount(self):
        print(f"Account Number : {self.accNo}")
        print(f"Account Holder : {self.name}")
        print(f"Type: {self.type_account}")
        print(f"Balance : {self.amount}")

def load_accounts():
    if not Path(FILE_NAME).exists():
        return []
    with open(FILE_NAME,"rb") as f:
        return pickle.load(f)

def save_accounts(accounts):
    with open(FILE_NAME,"wb") as f:
        pickle.dump(accounts,f)

def writeAccount():
    accounts=load_accounts()
    a=Account()
    a.createAccount()
    accounts.append(a)
    save_accounts(accounts)

def displayAll():
    accounts=load_accounts()
    if not accounts:
        print("\n\nNo records.")
        return
    for a in accounts:
        print("\n\n",a.accNo,a.name,a.type_account,a.amount,"\n")

def displaySp(num):
    for a in load_accounts():
        if a.accNo==num:
            a.showAccount()
            return
    print("\n\nAccount not found.")

def depositAndWithdraw(num,mode):
    accounts=load_accounts()
    for a in accounts:
        if a.accNo==num:
            if mode==1:
                amt=float(input("Enter amount to deposit: "))
                a.amount+=amt
                print("Deposit successful.")
            else:
                amt=float(input("Enter amount to withdraw: "))
                if amt>a.amount:
                    print("Insufficient balance.")
                else:
                    a.amount-=amt
                    print("Withdrawal successful.")
            save_accounts(accounts)
            return
    print("Account not found.")

def deleteAccount(num):
    accounts=load_accounts()
    new=[a for a in accounts if a.accNo!=num]
    if len(new)==len(accounts):
        print("\n\nAccount not found.\n\n")
    else:
        save_accounts(new)
        print("\n\nAccount deleted.\n\n")

def modifyAccount(num):
    accounts=load_accounts()
    for a in accounts:
        if a.accNo==num:
            a.name=input("Enter new account holder name: ")
            a.type_account=input("Enter new account type: ")
            a.amount=float(input("Enter new balance: "))
            save_accounts(accounts)
            print("Account updated.")
            return
    print("Account not found.")

def intro():
    print("\n\t\t\nBANK MANAGEMENT SYSTEM\n")

def main():
    intro()
    while True:
        print("\n1. NEW ACCOUNT")
        print("2. DEPOSIT AMOUNT")
        print("3. WITHDRAW AMOUNT")
        print("4. BALANCE ENQUIRY")
        print("5. ALL ACCOUNT HOLDER LIST")
        print("6. CLOSE AN ACCOUNT")
        print("7. MODIFY AN ACCOUNT")
        print("8. EXIT")
        ch=int(input("Enter your choice: "))
        if ch==1:
            writeAccount()
        elif ch==2:
            depositAndWithdraw(int(input("Account No: ")),1)
        elif ch==3:
            depositAndWithdraw(int(input("Account No: ")),2)
        elif ch==4:
            displaySp(int(input("Account No: ")))
        elif ch==5:
            displayAll()
        elif ch==6:
            deleteAccount(int(input("Account No: ")))
        elif ch==7:
            modifyAccount(int(input("Account No: ")))
        elif ch==8:
            print("\t\tThanks for using Bank Management System!\t\t")
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()

FILE_NAME="accounts.txt"
ADMIN_PIN="2002"

def ensure_file():
    try:
        open(FILE_NAME,"r").close()
    except FileNotFoundError:
        open(FILE_NAME,"w").close()    


def generate_account_number():
    ensure_file()

    try:
        with open(FILE_NAME,"r")as file:
            lines=file.readlines()
            if not lines:
                return 10000
            
            last_line=lines[-1].strip().split(",") 
            return int(last_line[0])+1
        
    except (ValueError,IndexError):
        return 10000       
        

def read_accounts():
    ensure_file()
    accounts=[]
    try:

        with open(FILE_NAME,"r")as file:
            for line in file:
                parts=line.strip().split(",")
                if len(parts)!=5:
                    continue

                acc_no,name,balance,pin,locked=parts
                accounts.append([acc_no,name,float(balance),pin,int(locked)])
    except ValueError:            
        pass
    return accounts           


def write_accounts(accounts):
    with open(FILE_NAME,"w")as file:
        for acc in accounts:
            file.write(f"{acc[0]},{acc[1]},{acc[2]},{acc[3]},{acc[4]}\n")


def create_account():

    acc_no=generate_account_number()
    name=input("enter name:- ")
    try:
        balance=float(input("enter initial balance:- "))
        if balance<0:
            print("balance cannot be negative..")
            return
    except ValueError:
        print("invalid balance input!!")
        return
    
    pin=input("enter pin:-")
    if not pin.isdigit() or len(pin)!=4:
        print("invalid pin!! must be 4 digits...")
        return

    with open(FILE_NAME,"a")as file:
        file.write(f"{acc_no},{name},{balance},{pin},0\n")
        print("\naccount create successfully!!")
        print(f"\nyour account number is:{acc_no}")


def deposite():
    acc_no=(input("enter a account number:- "))

    try:
        amount=float(input("enter deposite amount:-"))
        if amount<=0:
            print("amount must be positive....")
            return

    except ValueError:
        print("invalid amount enterd...")    
        return
    accounts=read_accounts()

    for i, acc in enumerate(accounts):
        if acc[0] == acc_no:
            if not verify_pin(acc):
               return
            acc[2]+=amount
            write_accounts(accounts)
            print("deposite succesfully!")
            print("new balance :",acc[2])
            print("account number:",acc_no)
            return
    print("account not found!")
    

def withdraw():
    acc_no=input("enter account number:-")
    
    try:
        amount=float(input("enter withdraw ammount:-"))
        if amount <=0:
            print("amount must be positive!!")
            return
    except ValueError:    
        print("invalid amount enterd!!")    
        return
    accounts=read_accounts()
    
    for acc in accounts:
        if acc[0]==acc_no:
            if not verify_pin(acc):
                write_accounts(accounts)
                return
            
            if acc[2]<amount:
                print("insufficient balance!!")
                return
            
            acc[2]-=amount
            write_accounts(accounts)
            print("withdrawl sucesfully!")
            print("name:",acc[1])
            print("account number:",acc_no)
            print("remaing balance:",acc[2])
            return

    print("account not fount!!!!!")


def verify_pin(acc):
    
    if acc[4]==1:
        print("account is locked!!")
        return False
    
    tries=3
    while tries>0:
        entered_pin=input("enter pin:-")
        if entered_pin==acc[3]:
            return True
        tries-=1
        print(f"wrong pin ! attempts left:{tries}")

    acc[4]=1
    print("account locked due to 3 wrong pin attempts! ")    
    return False


def admin_login():
    entered=input("entered admin pin:- ")
    if entered==ADMIN_PIN:
        print("admin access granted..")
        return True
    else:
        print("invalid admin pin!!")
        return False


def check_balance():
    acc_no=input("enter account number:-")

    accounts=read_accounts()

    for acc in accounts:
        if acc[0]==acc_no:
            if not verify_pin(acc):
                write_accounts(accounts)
                return
            
            print("name:",acc[1])
            print("balance:",acc[2])
            print("account number:",acc_no)
            return
        
    print("account not found!!!!")
    

while True:
    print("\n__________BANK MENU__________\n")
    print("1.creat account")
    print("2.deposite")
    print("3.withdraw")
    print("4.check balance")
    print("5.admin login")
    print("6.exit.....")

    choice=input("\nenter a choice:- ")

    if choice=="1":
        create_account()
    elif choice=="2":
        deposite()
    elif choice=="3":
        withdraw()
    elif choice=="4":
        check_balance()
    elif choice=="5":    
        if admin_login():
            print("\n----ADMIN MENU----")
            print("1. view all accounts")
            print("2.unlock an account\n")
            admin_choice=input("enter choice:-")
            if admin_choice=="1":
                accounts=read_accounts()
                for acc in accounts:
                    print(acc)
            elif admin_choice=="2":
                acc_no=input("enter account number to unlock:")
                accounts=read_accounts()
                for acc in accounts:
                    if acc[0]==acc_no:
                        acc[4]=0
                        write_accounts(accounts)
                        print("account unlock successfully..")
                        break
            else:
                print("account not found!!")

    elif choice=="6":
        print("thank you! exiting....")
        break            
    else:
        print("invalid choice! try again...")

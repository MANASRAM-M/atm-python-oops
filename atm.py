class Atm:
    def __init__(self,name,acc_no,balance):
        self.name=name
        self.acc_no=acc_no
        self.balance=balance


#Pin Authentication
    def authentication(self):
        attempt=3
        while attempt>0:
            try:
                entered_pin=int(input('Enter pin: '))
            except:
                print('Wrong input!!! -- Number only allowed')
                continue

            with open(r'D:\Data Analytics\Project\ATM_system\user_data', 'r') as f:
                for i in f:
                    data=(i.strip('\n').split(','))
                    name=data[0]
                    acc=int(data[1])
                    epin=int(data[2])
                    if acc==self.acc_no and epin==entered_pin:
                        print('Welcome ',name)
                        return True

            attempt-=1
            print(f"Invalid pin. No. of attempt left {attempt}")

        print('Card blocked -- Contact bank or reset pin')
        return False
        print()

#menu section
    def menu(self):
        while True:
            print('1. Check Balance\n2. Deposit\n3. Withdraw\n4. Transaction History\n5. Exit')
            try:
                option=int(input('Enter option: '))
            except:
                print('Invalid input --- Numeric only.')
                continue

            if option==1:
                self.check_balance()
                print('-'*100)
            elif option==2:
                self.deposit()
                print('-' * 100)
            elif option==3:
                self.withdraw()
                print('-' * 100)
            elif option==4:
                self.history()
                print('-' * 100)
            elif option==5:
                print('Exiting....')
                break
            else:
                print('Invalid option selected')

#Check_balance
    def check_balance(self):
        print(f'Balance: ₹{self.balance}')

#deposit
    def deposit(self):
        while True:
            try:
                amt=int(input('Enter amount: '))
            except:
                print('Invalid input --- Numeric only.')
                continue

            if amt<=0:
                print('Amount should be greater than 0')
            else:
                self.balance+=amt
                print(f'₹{amt} deposited successfully.')
                print(f'Balance: ₹{self.balance}')
                break
        with open('transaction.txt','a') as f:
            f.write(f'{self.acc_no},Deposit,{amt}\n')


#withdraw
    def withdraw(self):
        while True:
            try:
                cash=int(input('Enter amount: '))
            except:
                print('Invalid input --- Numeric only.')
                continue

            if cash<0:
                print('Amount should be greater than 0')
            elif cash%100!=0:
                print('Amount should be multiple of 100')
            elif self.balance<cash:
                print('Insufficient fund')
            else:
                self.balance-=cash
                print(f'₹{cash} debited from your account.')
                print(f'Balance: ₹{self.balance}')
                break
        with open('transaction.txt','a') as f:
            f.write(f'{self.acc_no},Withdraw,{cash}\n')

#View Transaction History
    def history(self):
        with open('transaction.txt','r') as f:
            for line in f:
                data=(line.strip().split(','))
                accno=int(data[0])
                t_type=data[1]
                amount=data[2]
                if accno==self.acc_no:
                    found=True
                    if t_type=='Deposit':
                        print(f'Deposited ₹{amount}')
                    elif t_type=='Withdraw':
                        print(f'Withdrew ₹{amount}')
        if not found:
            print('No transaction found')

#Method call
atm = Atm("Manas", 12345, 1000)

if atm.authentication():
    atm.menu()
else:
    print("Access Denied")

#-----------------------------------------------------END---------------------------------------------------------------
# Question 1: ATM System (OOP)
# # In the main program:
# Create an object of the ATM class
# Ask the user to enter the PIN
# If the PIN is correct, display a menu to:
# Check balance
# Deposit money
# Withdraw money
# Show account details
# Exit
# Note:
#  Your program must demonstrate the OOP concepts of
#  Class, Object, Encapsulation, Inheritance, and Polymorphism.

class Account:
    def __init__(self,account_number, holder_name, balance=0):
        self.__account_number = account_number
        self.__holder_name = holder_name
        self.__balance = balance

    def deposit_money(self,dep_amount):
        if dep_amount > 0:
            self.__balance += dep_amount
            print("Amount Deposited!!")
            print(f"Current Balance is {user.check_balance()}")
        else:
            print("Invalid amount")

    def withdraw_money(self,with_amount):
        if 0 < with_amount <= self.__balance:
            self.__balance -= with_amount
            print("Withdraw Successfullly!!")
        else:
            print("Insufficient Balance")

    def check_balance(self):
        return self.__balance
    
    def show_details(self):
        print("\nShow Account Details")
        print(f"Account Number : {self.__account_number}")
        print(f"Account Holder Name : {self.__holder_name}")
        print(f"Balance : {self.__balance}")

class ATM(Account):
    def __init__(self, account_number, holder_name, balance,pin):
        super().__init__(account_number, holder_name, balance)

        self.__pin = pin

    def validate_pin(self,user_pin):
        return self.__pin == user_pin
    
    def show_details(self):
        print("\nATM account details ")
        return super().show_details()
    

user = ATM(422322,"Adithya",6000,7024)
user_pin = int(input("Enter the PIN: "))

if user.validate_pin(user_pin):
    while True:
        print("\nACCOUNT DETAILS")
        print("1.Deposit Money")
        print("2.Withdraw Money")
        print("3.Check Balance")
        print("4.Show Account Details")
        print("5.Exit")
        
        choice = int(input("Enter your choice : "))

        if choice == 1:
            dep_amount = int(input("Enter the amount to deposit: "))
            user.deposit_money(dep_amount)
        elif choice == 2:
            with_amount = int(input("Enter the amount to withdraw: "))
            user.withdraw_money(with_amount)
        elif choice == 3:
            print(f"Current Balance - {user.check_balance()}")
        elif choice == 4:
            user.show_details()
        elif choice == 5:
            print("Exiting from ATM")
            break
        else:
            print("Invalid Choice")
else:
    print("Incorrect PIN")


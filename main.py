import atm_operations as atm
def main():
    while True:
        print("1. check balance")
        print("2. deposit money")
        print("3. withdraw money")
        print("4. get statement")
        print("5. exit")
        
        choice= int(input("enter choice: "))
        if(choice==1):
            print(atm.display_balance())
        elif(choice==2):
            amount=int(input("enter amount to deposit: "))
            print(atm.deposit_money(amount))
        elif(choice==3):
            amount=int(input("enter amount to withdraw: "))
            if amount<=0:
                print("invalid amount!")
            else:
                print(atm.withdraw_money(amount))
        elif(choice==4):
            statement=atm.get_statement()
            for transaction in statement:
                print(transaction)
        elif(choice==5):
            print("Thanks for visit!")
            break
        else:
            print("invalid choice! please try again.")

main()
        
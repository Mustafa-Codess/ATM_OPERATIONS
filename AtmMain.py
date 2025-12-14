from ATM_Menu import menu
from CreateAccount import createAcc
from Deposit import deposit
from withDraw import withdraw
from balanceEnquiry import balanceEnquiry
from pinChange import pinChange
from fundsTransfer import fundsTranfer


def main():

      while(True):

            menu()


            try:
                  ch = int(input("Enter your Choice for Operation: "))

                  match(ch):
                        case 1:
                              createAcc()
                              
                        case 2:
                              deposit()
                              
                        case 3:
                              withdraw()
                        
                        case 4:
                              balanceEnquiry()
                              
                        case 5:
                              pinChange()
                              print("Thx for using this Program")
                              

                        case 6:
                              fundsTranfer()
                        
                        case 7:
                              print("Thx for using this Program")
                              break
                        case _:
                              print("Ur Selection of Operation is wrong-try again")

            except ValueError:
                        print("Don't Enter Alnums,str,symbols for Choice of Operation")


if __name__ == "__main__":
    main()
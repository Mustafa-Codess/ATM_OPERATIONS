import mysql.connector as db
from dbConnection import get_connection

def balanceEnquiry():

    try:

        acc_no = input("Enter Acc no. to check your balance: ").strip()
        pin = input("Enter your Pin: ")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT name, balance, pin FROM accounts WHERE acc_no = %s", (acc_no,))
        record = cur.fetchone()
            
        if record is None:
            print("Account number does not exist.")
            return   # Stops execution
        
        elif record[2] != pin:
            print("Pin is Incorrect!")
            return
        else:
            current_balance = record[1]
            print(f"Account Holder: {record[0]}")
            print(f"Your Current Account Balance is: {current_balance:.2f}")


    except ValueError:
        print("Invalid Input.")
    except db.DatabaseError as e:
        print("Database error during Balance Enquiry:", e)
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass

# balanceEnquiry()

    
      
import mysql.connector as db
from dbConnection import get_connection

def withdraw():

    try:

        acc_no = input("Enter Acc no. from which withdraw your Amount: ").strip()
        pin = input("Enter your Pin: ")
        withdraw_amt = float(input("Enter withdraw amount: "))

        if withdraw_amt <= 0:
            print("Amount must be positive.")
            return
        
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT balance FROM accounts WHERE acc_no = %s", (acc_no,))
        record = cur.fetchone()
        
        if record is None:
            print("Account number does not exist.")
            return   # Stops execution
        
        cur.execute("SELECT pin FROM accounts WHERE acc_no = %s", (acc_no,))
        chkPin = cur.fetchone()

        for p in chkPin:
            if p != pin:
                print("Pin is Incorrect!")
                return
        
        current_balance = float(record[0])
        print(f"Your Current Balance: {current_balance:.2f}")
        if withdraw_amt > current_balance :
            print("Insufficient Balance!")
            return

        updated_amt = current_balance - withdraw_amt

        cur.execute("UPDATE accounts SET balance = %s WHERE acc_no = %s",(updated_amt,acc_no))

        conn.commit()
        print(f"Withdraw Amount is: {withdraw_amt}")
        print(f"Your Remaining Balance: {updated_amt}")

    except ValueError:
        print("Invalid Input.")
    except db.DatabaseError as e:
        print("Database error during withdraw:", e)
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass

# withdraw()
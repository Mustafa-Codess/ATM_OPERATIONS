
from dbConnection import get_connection
import mysql.connector as db
def fundsTranfer():
    try:
        acc_no = input("Enter Acc no.: ").strip()
        pin = input("Enter your Pin: ")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT balance, pin FROM accounts WHERE acc_no = %s", (acc_no,))
        record = cur.fetchone()

        if record is None:
            print("Account number does not exist.")
            return

        if pin != record[1]:
            print("Pin is Incorrect!")
            return

        current_balance = float(record[0])

        rec_acc_no = input("Enter Receiver's Acc_No: ").strip()
        if rec_acc_no == acc_no:
            print("Don't enter your own account number!")
            return

        cur.execute("SELECT balance FROM accounts WHERE acc_no = %s", (rec_acc_no,))
        rec_record = cur.fetchone()

        if rec_record is None:
            print("Receiver's Account Not Found!")
            return

        rec_current_balance = float(rec_record[0])

        sending_amt = float(input("Enter amount to send: "))
        if sending_amt <= 0:
            print("Please enter a positive amount!")
            return

        if sending_amt > current_balance:
            print("You do not have sufficient balance!")
            return

        transaction_pin = input("Confirm your Pin to transfer funds: ")
        if transaction_pin != record[1]:
            print("Pin was Incorrect! No amount was debited")
            return

        sender_updated_balance = current_balance - sending_amt
        receiver_updated_balance = rec_current_balance + sending_amt

        cur.execute(
            "UPDATE accounts SET balance = %s WHERE acc_no = %s",
            (sender_updated_balance, acc_no)
        )
        cur.execute(
            "UPDATE accounts SET balance = %s WHERE acc_no = %s",
            (receiver_updated_balance, rec_acc_no)
        )

        conn.commit()
        print("Amount transferred successfully!")

    except ValueError:
        print("Invalid input.")
    except db.DatabaseError as e:
        print("Database error during transfer:", e)
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass

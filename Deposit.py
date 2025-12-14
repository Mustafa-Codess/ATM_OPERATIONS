import mysql.connector as db
from dbConnection import get_connection

def deposit():
    try:
        acc_no = input("Enter Acc no. to which deposit your Amount: ").strip()
        deposit_amount = float(input("Enter amount to be deposit: "))

        if deposit_amount <= 0:
            print("Amount must be positive.")
            return

        conn = get_connection()
        cur = conn.cursor()

        # SAFE query
        cur.execute("SELECT balance FROM accounts WHERE acc_no = %s", (acc_no,))
        record = cur.fetchone()

        if record is None:
            print("Account number does not exist.")
            return   # Stops execution

        current_balance = float(record[0])
        print(f"Your Current Balance: {current_balance:.2f}")

        updated_amt = current_balance + deposit_amount

        cur.execute(
            "UPDATE accounts SET balance = %s WHERE acc_no = %s",
            (updated_amt, acc_no)
        )

        conn.commit()
        print(f"Deposited {deposit_amount:.2f}. New balance: {updated_amt:.2f}")

    except ValueError:
        print("Invalid amount entered.")
    except db.DatabaseError as e:
        print("Database error during deposit:", e)
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass

# deposit()

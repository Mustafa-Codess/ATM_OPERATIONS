import mysql.connector as db
from dbConnection import get_connection


def pinChange():

    try:

        acc_no = input("Enter Acc no. to change your pin: ").strip()
        pin = input("Enter your existing Pin: ")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT pin FROM accounts WHERE acc_no = %s", (acc_no,))
        record = cur.fetchone()
            
        if record is None:
            print("Account number does not exist.")
            return   # Stops execution
        
        elif record[0] != pin:
            print("Pin is Incorrect!")
            return
        
        else:
            new_pin = input("Enter New 4-6 digit PIN: ")

            if not new_pin.isdigit() or not (4 <= len(new_pin) <= 6):
                print("PIN must be 4-6 digits.")
                return
            
            cur.execute("UPDATE accounts SET pin = %s WHERE acc_no = %s",(new_pin,acc_no))
            conn.commit()
            if cur.rowcount > 0:
                print("Pin Changed Successfully!")

    except ValueError:
        print("Invalid Input.")
    except db.DatabaseError as e:
        print("Database error during pin change:", e)
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass
        
# pinChange()
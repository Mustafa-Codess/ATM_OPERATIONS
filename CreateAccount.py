
from dbConnection import get_connection
import mysql.connector as db

def createAcc():
    while True:
        try:
            name = input("Enter name of Acc holder: ").strip()

            if not name.isalpha():
                raise ValueError

            pin = input("Set 4-6 digit PIN: ")
            if not pin.isdigit() or not (4 <= len(pin) <= 6):
                print("PIN must be 4-6 digits.")
                return

            balance = float(input("Enter your first Deposit amount: "))

            conn = get_connection()
            cur = conn.cursor()

            query = """
                INSERT INTO accounts (name, pin, balance)
                VALUES (%s, %s, %s)
            """

            cur.execute(query,(name, pin, balance))
            conn.commit()

            if cur.rowcount > 0:
                print("Account created successfully.")
                print("Account No:", cur.lastrowid)

            while True:
                ch = input("Do you want to create another account (yes/no): ").strip().lower()

                if ch == "yes":
                    break   # go back to outer loop → create another account

                elif ch == "no":
                    print("Thanks for using this program")
                    return  # exit 

                else:
                    print("Invalid input! Please enter 'yes' or 'no'.")

                    
                    

        except ValueError:
            print("Invalid input. Name must contain only alphabets.")
        except db.DatabaseError as e:
            print("Database Error:", e)
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass


# createAcc()

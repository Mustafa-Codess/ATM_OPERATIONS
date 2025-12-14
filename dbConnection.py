
import mysql.connector as db
from mysql.connector import Error


def get_connection():
    try:
        conn = db.connect(
        host = 'localhost',
        user = 'root',
        password = 'admin123',
        database = 'ATM'
        )
        if conn.is_connected():
            # print("connected")
            return conn
        else:
            raise Error("Unable to connect to DB")
    except Error as e:
        raise
# get_connection()
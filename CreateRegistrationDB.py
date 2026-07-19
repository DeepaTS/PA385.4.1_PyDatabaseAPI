# PA 385.4.1 - Practice Assignment - Python Database API
# =======================================================
import mysql.connector as myDbConn
from mysql.connector import Error
try:
    #Connect to MySQL Server
    #-------------------------
    conn = myDbConn.connect(host="localhost", user="root", password="root", port=3306)
    cursor = conn.cursor()

    #Creating Database "RegistrationDB": 
    #-----------------------------------
    cursor.execute("CREATE DATABASE IF NOT EXISTS RegistrationDB")
    print("Database created successfully!")
#Catch the Error
except Error as e:
    print("Failed to create DB {}".format(e))
#Closing the connection
finally:
   if conn.is_connected():
    conn.close()
    print("MySQL connection is closed")
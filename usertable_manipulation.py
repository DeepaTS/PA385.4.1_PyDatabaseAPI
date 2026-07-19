import mysql.connector as myDbConn
from mysql.connector import Error

def generate_user_table():
    try:
        Conn = myDbConn.connect(database='RegistrationDB', user='root',password='root', port ='3306')
        cursor = Conn.cursor()
        myquery = "CREATE TABLE `User` (`Id` INT AUTO_INCREMENT PRIMARY KEY,\
                    `Email` varchar(100) NOT NULL,\
                    `Name` varchar(50) NOT NULL,\
                    `Password` varchar(50) NOT NULL)"
                    
        cursor.execute(myquery)
        print("Table is created")

        mySql_insert_query = """INSERT INTO User (Email, Name, Password) 
                           VALUES (%s, %s, %s) """

        records_to_insert = [('ywbaek@perscholas.org', 'young', 'letsgomets'),
                         ('mcordon@perscholas.org', 'marcial', 'perscholas'),
                         ('mhaseeb@perscholas.org', 'haseeb', 'platform')]

        cursor.executemany(mySql_insert_query, records_to_insert)
        Conn.commit()
        print(cursor.rowcount, "Record inserted successfully into User table")


    # except Error as e:
    #     print("Failed tocreate table {}".format(e))
    except Error as e:
        print("Database error:", e)
    finally:
        if Conn.is_connected():
            cursor.close()
            Conn.close()
            print("MySQL connection is closed")


def get_all_users():
    try:
        conn = myDbConn.connect(host="localhost",user="root",password="root",database="RegistrationDB")

        cursor = conn.cursor()

        query = "SELECT * FROM `User`"
        cursor.execute(query)

        users = cursor.fetchall() # get all records
        print("Total number of rows in table: ", cursor.rowcount)
        print("\nPrinting each row")  
        #print(users)  
        for row in users:
            print(row)
            print("Email: ", row[1])
            print("Name: ", row[2])
            print("Password:", row[3], "\n" )
        
    except Error as e:
        print("Failed to retrieve users:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


def get_user_by_name(name):
    try:
        conn = myDbConn.connect(host="localhost",user="root",password="root",database="RegistrationDB")
        cursor = conn.cursor()
        
        query = "SELECT * FROM `User` WHERE Name = %s"
        cursor.execute(query, (name,))
        users =  cursor.fetchone()
        
        if users:
            print(f"{users[2]}'s Email is '{users[1]}' and password is '{users[3]}'")
        else:
            print("User not found.")
                         
    except Error as e:
        print("Failed to get user:", e)
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


def validate_user(email, password):
    try:
        conn = myDbConn.connect(host="localhost",user="root",password="root",database="RegistrationDB")
        cursor = conn.cursor()
        query = "SELECT * FROM `User` WHERE Email = %s AND Password = %s"
        
        cursor.execute(query, (email, password))
        user = cursor.fetchone()

        if user:
            return True
        else:
            return False

    except Error as e:
        print("Failed to validate user:", e)
        return False
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def update_user(email, name, password):

    try:
        conn = myDbConn.connect(host="localhost",user="root",password="root",database="RegistrationDB")
        cursor = conn.cursor()
        
        query = "UPDATE `User` SET Name = %s, Password = %s WHERE Email = %s"
        
        cursor.execute(query, (name, password, email))
        conn.commit()
        
        if cursor.rowcount > 0:
            print("User updated successfully.")
        else:
            print("No user found with that email.")

    except Error as e:
        print("Failed to update user:", e)
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# Main menu function
def main():
    #generate_user_table()
    while True:
        # Display the menu
        print("\nWhich action do you want to do?")
        print("1. Get all users.")
        print("2. Get user by name.")
        print("3. Validate user by email and password.")
        print("4. Update the user detail by given email.")
        print("5. Quit")

        # Get the user's choice
        choice = input("Enter your choice: ")

        # Call the appropriate function
        if choice == "1":
            get_all_users()

        elif choice == "2":
            name = input("Enter the user name: ")
            get_user_by_name("name")

        elif choice == "3":
            email = input("Enter user's email: ")
            password = input("Enter user's password: ")

            if validate_user(email, password):
                print("The users email and password are valid.")
            else:
                print("Invalid email or password")

        elif choice == "4":
            email = input("Enter user's email: ").strip()
            name = input("Enter the user name to update: ")
            password = input("Enter user's password to update: ")

            update_user(email, name, password)

        elif choice == "5":
            print("Program ended.")
            break

        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()



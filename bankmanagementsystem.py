import mysql.connector as a
import tkinter as tk
from tkinter import messagebox

# Connecting to MYSQL server
con = a.connect(host="localhost", user="root", passwd="pass1234")
cur = con.cursor()
# Create a new database
cur.execute("CREATE DATABASE IF NOT EXISTS bankmanagementsystem")
# Establish database connection
con = a.connect(host="localhost", user="root", passwd="pass1234" , database="bankmanagementsystem")
cur = con.cursor()

# Function to create the tables and insert sample data
def create_tables():
    # 1. Create LoginCred Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS logincred (
            customer_id INT PRIMARY KEY AUTO_INCREMENT,
            username VARCHAR(50) NOT NULL UNIQUE,
            password VARCHAR(50) NOT NULL
        )
    """)
    
    # 2. Create Account Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS account ( 
            customer_id INT AUTO_INCREMENT,
            acno INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            dob DATE NOT NULL,
            phone BIGINT NOT NULL,
            address VARCHAR(255) NOT NULL,
            opening_balance FLOAT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES logincred(customer_id)
        )
    """)

    # 3. Create Amount Table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS amount (
            customer_id INT AUTO_INCREMENT,
            acno INT UNIQUE,
            name VARCHAR(100) NOT NULL,
            balance FLOAT NOT NULL,
            PRIMARY KEY (customer_id),
            FOREIGN KEY (acno) REFERENCES account(acno)
        )
    """)

    # Insert sample data into LoginCred Table
    cur.execute("""
        INSERT IGNORE INTO logincred (username, password) VALUES
        ('johndoe', 'password123'),
        ('janesmith', 'mysecurepwd'),
        ('robertbrown', 'passw0rd')
    """)
    con.commit()

    # Insert sample data into Account Table
    cur.execute("""
        INSERT IGNORE INTO account (acno, name, dob, phone, address, opening_balance) VALUES
        (1001, 'John Doe', '1990-05-15', 1234567890, '123 Elm Street, NY', 1500.00),
        (1002, 'Jane Smith', '1985-07-20', 9876543210, '456 Oak Avenue, LA', 2000.00),
        (1003, 'Robert Brown', '1978-09-12', 5556667778, '789 Pine Road, SF', 500.00)
    """)
    con.commit()

    # Insert sample data into Amount Table
    cur.execute("""
        INSERT IGNORE INTO amount (acno, name, balance) VALUES
        (1001, 'John Doe', 1500.00),
        (1002, 'Jane Smith', 2000.00),
        (1003, 'Robert Brown', 500.00)
    """)
    con.commit()

    return

# Function to initialize a full-screen window
def make_fullscreen(window):
    window.attributes("-fullscreen", True)

# Exit fullscreen mode
def exit_fullscreen(window):
    window.attributes("-fullscreen", False)

# Function to register new users
def register():
    def register_user():
        u = entry_username.get().strip()
        p = entry_password.get().strip()
        ac = int(entry_ac.get())
        n = entry_name.get()
        db = entry_dob.get()
        ph = int(entry_phone.get())
        ad = entry_address.get()
        ob = float(entry_balance.get())

        if not u or not p:
            messagebox.showerror("Input Error", "Username and Password cannot be empty!")
            return

        try:
            # Insert data into the logincred table
            sql = "INSERT INTO logincred(username,password) values ('{}','{}')".format(u,p)
            create_tables()
            cur.execute(sql)
            sql1="insert into account(acno,name,dob,phone,address,opening_balance) values({},'{}','{}',{},'{}',{})".format(ac,n,db,ph,ad,ob)
            cur.execute(sql1)
            sql2="insert into amount(acno,name,balance) values({},'{}',{})".format(ac,n,ob)
            cur.execute(sql2)
            con.commit()
            messagebox.showinfo("Success", "Account created successfully! You can now log in.")
            win.destroy()
            login()  # Call the login function
        except a.IntegrityError:
            messagebox.showerror("Database Error", "Username already exists!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Registration window
    win = tk.Tk()
    win.title("Register New User")
    make_fullscreen(win)

    # UI Elements for Registration
    tk.Label(win, text="Username:", font=("Arial", 14)).grid(row=0, column=0, pady=10)
    entry_username = tk.Entry(win, font=("Arial", 14))
    entry_username.grid(row=0, column=1, pady=10)

    tk.Label(win, text="Password:", font=("Arial", 14)).grid(row=1, column=0, pady=10)
    entry_password = tk.Entry(win, font=("Arial", 14), show="*")  # `show="*"` to hide the password
    entry_password.grid(row=1, column=1, pady=10)
    
    tk.Label(win, text="Account Number:", font=("Arial", 14)).grid(row=2, column=0, pady=10)
    entry_ac = tk.Entry(win, font=("Arial", 14))
    entry_ac.grid(row=2, column=1, pady=10)

    tk.Label(win, text="Name:", font=("Arial", 14)).grid(row=3, column=0, pady=10)
    entry_name = tk.Entry(win, font=("Arial", 14))
    entry_name.grid(row=3, column=1, pady=10)

    tk.Label(win, text="Date of Birth (YYYY-MM-DD):", font=("Arial", 14)).grid(row=4, column=0, pady=10)
    entry_dob = tk.Entry(win, font=("Arial", 14))
    entry_dob.grid(row=4, column=1, pady=10)

    tk.Label(win, text="Phone Number:", font=("Arial", 14)).grid(row=5, column=0, pady=10)
    entry_phone = tk.Entry(win, font=("Arial", 14))
    entry_phone.grid(row=5, column=1, pady=10)

    tk.Label(win, text="Address:", font=("Arial", 14)).grid(row=6, column=0, pady=10)
    entry_address = tk.Entry(win, font=("Arial", 14))
    entry_address.grid(row=6, column=1, pady=10)

    tk.Label(win, text="Opening Balance:", font=("Arial", 14)).grid(row=7, column=0, pady=10)
    entry_balance = tk.Entry(win, font=("Arial", 14))
    entry_balance.grid(row=7, column=1, pady=10)

    tk.Button(win, text="Open New Account", command=register_user, font=("Arial", 14)).grid(row=8, column=1, pady=20)
    tk.Button(win, text="Already have an Account? Login", command=lambda: [win.destroy(), login()], font=("Arial", 12)).grid(row=9, column=1)
    tk.Button(win, text="Exit Fullscreen", command=lambda: exit_fullscreen(win), font=("Arial", 10)).grid(row=10, column=1)
    win.mainloop()

# Function to log in registered users
def login():
    def login_user():
        u = entry_username.get().strip()
        p = entry_password.get().strip()

        if not u or not p:
            messagebox.showerror("Input Error", "Username and Password cannot be empty!")
            return

        # Check if the user exists in the logincred table
        sql = "SELECT * FROM logincred WHERE username = '{}' AND password = '{}'".format(u,p)
        cur.execute(sql)
        result = cur.fetchone()

        if result:
            messagebox.showinfo("Success", "Login successful!")
            cur.execute("select customer_id from logincred where username='{}'".format(u))
            myresult=cur.fetchone()
            login_win.destroy()
            main_window(myresult[0])
            # Proceed to the main application/dashboard
        else:
            messagebox.showerror("Error", "Invalid Username or Password!")

    # Login window
    login_win = tk.Tk()
    login_win.title("User Login")
    make_fullscreen(login_win)

    # UI Elements for Login
    tk.Label(login_win, text="Username:", font=("Arial", 14)).grid(row=0, column=0, pady=10, padx=20, sticky="e")
    entry_username = tk.Entry(login_win, font=("Arial", 14))
    entry_username.grid(row=0, column=1, pady=10, padx=20)

    tk.Label(login_win, text="Password:", font=("Arial", 14)).grid(row=1, column=0, pady=10, padx=20, sticky="e")
    entry_password = tk.Entry(login_win, font=("Arial", 14), show="*")
    entry_password.grid(row=1, column=1, pady=10, padx=20)

    tk.Button(login_win, text="Login", command=login_user, font=("Arial", 14)).grid(row=2, column=1, pady=20)
    tk.Button(login_win, text="Open New Account", command=lambda: [login_win.destroy(), register()], font=("Arial", 12)).grid(row=3, column=1)
    tk.Button(login_win, text="Exit Fullscreen", command=lambda: exit_fullscreen(login_win), font=("Arial", 10)).grid(row=4, column=1)

# Main Bank Management Window
def main_window(id):
    root = tk.Tk()
    root.title("Bank Management System")
    make_fullscreen(root)
    

    # Deposit Amount Function 
    def depoamt(i):
        def deposit(x):
            try:
                # Fetch input values
                am = float(entry_amount.get())

                # Fetch current balance
                cur.execute("select acno from account where customer_id={}".format(x))
                data=cur.fetchone()
                ac=data[0]
                sql="select balance from amount where acno= {}".format(ac)
                cur.execute(sql)
                result=cur.fetchone()

                if result:  # If account exists
                    new_balance = result[0] + am
                    update_sql = "update amount set balance={} where acno={}".format(new_balance,ac)
                    cur.execute(update_sql)
                    con.commit()
                    messagebox.showinfo("Success", f"Amount deposited successfully!\nNew Balance: {new_balance}")
                    win.destroy()
                else:
                    messagebox.showerror("Error", "Account not found!")
            except ValueError:
                messagebox.showerror("Input Error", "Please enter valid numeric values!")
            except Exception as e:
                messagebox.showerror("Error", str(e))

        
        win = tk.Toplevel()
        win.title("Deposit Amount")
        make_fullscreen(win)

        # UI Elements
        tk.Label(win, text="Amount to Deposit:", font=("Arial", 14)).grid(row=1, column=0, pady=10)
        entry_amount = tk.Entry(win, font=("Arial", 14))
        entry_amount.grid(row=1, column=1, pady=10)
        tk.Button(win, text="Deposit", command=lambda:deposit(i), font=("Arial", 14)).grid(row=2, column=1, pady=20)
        tk.Button(win, text="Exit Fullscreen", command=lambda: exit_fullscreen(win), font=("Arial", 10)).grid(row=3, column=1)
        
    # Withdraw Amount Function with Receipt Printing Option
    def witham(i):
        def withdraw(x):
            try:
                # Fetch input values
                am = float(entry_amount.get())

                # Fetch current balance
                cur.execute("select acno from account where customer_id={}".format(x))
                data=cur.fetchone()
                ac=data[0]
                sql = "select balance from amount where acno={}".format(ac)
                cur.execute(sql)
                result = cur.fetchone()

                if result:  # If account exists
                    current_balance = result[0]
                    if current_balance >= am:  # Ensure sufficient balance
                        new_balance = current_balance - am
                        update_sql = "update amount set balance={} where acno={}".format(new_balance,ac)
                        cur.execute(update_sql)
                        con.commit()
                    
                        # Print receipt
                        receipt = f"Withdrawal Receipt\nAccount Number: {ac}\nWithdrawal Amount: {am}\nNew Balance: {new_balance}"
                        messagebox.showinfo("Success", "Withdrawal successful!\n" + receipt)
                    
                        # Ask if the user wants to print the receipt
                        print_receipt = messagebox.askyesno("Print Receipt", "Do you want to print the receipt?")
                        if print_receipt:
                            # Printing receipt (you can customize this part for actual printing)
                            print(receipt)  # This can be connected to an actual printer in real scenarios
                        win.destroy()
                    else:
                        messagebox.showerror("Insufficient Balance", "Not enough balance to complete the withdrawal!")
                else:
                    messagebox.showerror("Error", "Account not found!")
            except ValueError:
                messagebox.showerror("Input Error", "Please enter valid numeric values!")
            except Exception as e:
                messagebox.showerror("Error", str(e))


        win = tk.Toplevel()
        win.title("Withdraw Amount")
        make_fullscreen(win)

        # UI Elements for Withdraw
        tk.Label(win, text="Amount to Withdraw:", font=("Arial", 14)).grid(row=1, column=0, pady=10)
        entry_amount = tk.Entry(win, font=("Arial", 14))
        entry_amount.grid(row=1, column=1, pady=10)

        tk.Button(win, text="Withdraw", command=lambda:withdraw(i), font=("Arial", 14)).grid(row=2, column=1, pady=20)
        tk.Button(win, text="Exit Fullscreen", command=lambda: exit_fullscreen(win), font=("Arial", 10)).grid(row=3, column=1)
        
    # Balance Function 
    def balance(i):
        # Create a new window to check balance
        win = tk.Toplevel()
        win.title("Check Balance")
        make_fullscreen(win)
        try:

            # Query to fetch the balance from the database
            cur.execute("select acno from account where customer_id={}".format(i))
            data=cur.fetchone()
            ac=data[0]
            sql = "select*from amount where acno={}".format(ac)
            cur.execute(sql)
            result = cur.fetchone()

            if result:  # If account exists
                balance = result[3]
                messagebox.showinfo("Account Balance", f"Balance for Account {ac} is: {balance}")
            else:
                messagebox.showerror("Error", "Account not found!")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid account number!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

        
    # Function to display account details 
    def dispacc(i):
        # Create a new window to display account details
        win = tk.Toplevel()
        win.title("Display Account Details")
        make_fullscreen(win)
        try:

            # Query to fetch account details from the database
            cur.execute("select acno from account where customer_id={}".format(i))
            data=cur.fetchone()
            ac=data[0]
            sql = "SELECT * FROM account NATURAL JOIN amount where acno={}".format(ac)
            cur.execute(sql)
            result = cur.fetchone()

            if result:  # If account exists
                account_details = f"""
                Customer_id : {result[0]}
                Account Number: {result[1]}
                Name: {result[2]}
                Date of Birth: {result[3]}
                Phone: {result[4]}
                Address: {result[5]}
                Opening Balance: {result[6]}
                Current Balance: {result[7]}
                    
                """
                messagebox.showinfo("Account Details", account_details)
            else:
                messagebox.showerror("Error", "Account not found!")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid account number!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

        


    # Function to close an account 
    def closeac(i):
        # Create a new window to close the account
        win = tk.Toplevel()
        win.title("Close Account")
        make_fullscreen(win)

        try:

            # Query to check if the account exists
            cur.execute("select acno from account where customer_id={}".format(i))
            data=cur.fetchone()
            ac=data[0]
            sql_check = "select*from account where acno={}".format(ac)
            cur.execute(sql_check)
            account = cur.fetchone()

            if account:  # If account exists
                # Confirm deletion with the user
                confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete account {ac}?")

                if confirm:
                    # Deleting the account
                    cur.execute("select*from amount where acno={}".format(ac))
                    result=cur.fetchone()
                    cust_id=result[0]
                    sql = "delete from amount where acno={}".format(ac)
                    sql1 = "delete from account WHERE acno = {}".format(ac)
                    sql2 = "delete from logincred where customer_id={}".format(cust_id)
                    cur.execute(sql)
                    cur.execute(sql1)
                    cur.execute(sql2)
                    con.commit()
                    
                    
                    # Show success message
                    messagebox.showinfo("Success", f"Account {ac} has been deleted successfully!")
                    win.destroy()
                else:
                    messagebox.showinfo("Cancelled", "Account deletion has been cancelled.")
            else:
                messagebox.showerror("Error", "Account not found!")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid account number!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

        
        
    def exit():
        root.quit()
        con.close()

    
    # Main UI
    tk.Label(root, text="Bank Management System", font=("Arial", 24)).pack(pady=20)
    tk.Button(root, text="1.DEPOSIT AMOUNT", command=lambda:depoamt(id), font=("Arial", 16), width=30).pack(pady=10)
    tk.Button(root, text="2.WITHDRAW AMOUNT", command=lambda:witham(id), font=("Arial", 16), width=30).pack(pady=10)
    tk.Button(root, text="3.BALANCE AMOUNT", command=lambda:balance(id), font=("Arial", 16), width=30).pack(pady=10)
    tk.Button(root, text="4.DISPLAY CUSTOMER DETAILS", command=lambda:dispacc(id), font=("Arial", 16), width=30).pack(pady=10)
    tk.Button(root, text="5.CLOSE AN ACCOUNT", command=lambda:closeac(id), font=("Arial", 16), width=30).pack(pady=10)
    tk.Button(root, text="Exit Fullscreen", command=lambda: exit_fullscreen(root), font=("Arial", 12)).pack(pady=10)
    tk.Button(root, text="Exit", command=exit, font=("Arial", 16), width=25).pack(pady=10)

    root.mainloop()

# Start the register window
register()

        
        
       
        

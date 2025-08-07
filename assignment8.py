# Create Bank App
# ✅ Core Features (Exercises)
# 1. 🔐 Create Account
# # Ask user for name and opening balance
# # Generate a unique account number (e.g., just increment a counter)

# 2. 💰 Deposit Money
# # Ask for account number and deposit amount
# # Add amount to existing balance

# 3. 🏧 Withdraw Money
# # Ask for account number and withdrawal amount
# # Ensure sufficient balance before withdrawal

# 4. 📊 Check Balance
# # Display account name and balance for a given account number

# 5. 🗂️ View All Accounts
# # Loop through accounts and print summary


# 1. 🔐 Create Account

acs = {}           # A dictionary to store the account details
ac_counter = 960050400  # Starting account number

def create_account():
    global ac_counter

    name = input("Enter your name: ")  # Ask user for name

    open_bal = input("Enter opening balance: ")  # Ask user for opening balance

    # Convert the input to a number
    try:
        open_bal = float(open_bal)
    except:
        print("Invalid balance amount. Please enter a number.")
        return

    ac_counter = ac_counter + 1  # Increase account number by 1
    ac_num = ac_counter       # Save it as the new account number

    # Store info in the accounts dictionary
    acs[ac_num] = {
        "name": name,
        "balance": open_bal
    }

    # Show success message
    print("Account created successfully with EbenBank!")
    print("Account Name:", name)
    print("Account Number:", ac_num)
    print("Opening Balance:", open_bal)

create_account()


# 2. 💰 Deposit Money

def deposit_money():
    # Ask for account number
    ac_num_input = input("Enter your account number: ")

    # Try to convert to integer
    try:
        ac_num = int(ac_num_input)
    except:
        print("Invalid account number. Please enter numbers only.")
        return

    # Check if account exists
    if ac_num not in acs:
        print("Account number not valid.")
        return

    # Ask for deposit amount
    dep_input = input("Enter amount to deposit: ")

    # Try to convert deposit to float
    try:
        deposit_amount = float(dep_input)
    except:
        print("Invalid deposit amount. Please enter only numbers.")
        return

    # Add deposit to current balance
    acs[ac_num]["balance"] = acs[ac_num]["balance"] + deposit_amount

    # Show success message
    print("You are on your way to building wealth and not chopping fufu with it!😈😈😈😈😈😈😈")
    print("Account Number:", ac_num)
    print("New Balance:", acs[ac_num]["balance"])

deposit_money()


# 3. 🏧 Withdraw Money

def withdraw_money():
    ac_num_input = input("Enter your account number: ")
    
    try:
        ac_num = int(ac_num_input)
    except:
        print("Wrong account number!! Are you not a thief????😈😈")
        return

    # Check if the account exists
    if ac_num not in acs:
        print("Account not found!! You are definately a thief????😈😈")
        return

    amount_input = input("Enter amount to withdraw: ")

    try:
        amount = float(amount_input)
    except:
        print("Invalid withdrawal amount.")
        return

    # Check if there's enough balance
    if amount > acs[ac_num]["balance"]:
        print("Insufficient balance, where should we get that money for you from 😈😈😈😈.")
        return

    # Subtract the amount from the account balance
    acs[ac_num]["balance"] -= amount

    print("Fufu money is ready!")
    print("New Balance for", acs[ac_num]["name"] + ":", acs[ac_num]["balance"])

withdraw_money()


# 4. 📊 Check Balance

def check_balance():
    ac_num_input = input("Enter your account number to check balance: ")

    try:
        ac_num = int(ac_num_input)
    except:
        print("That doesn’t look like a valid account number 😑.")
        return

    if ac_num not in acs:
        print("Account not found. Are you dreaming? 💤")
        return

    name = acs[ac_num]["name"]
    balance = acs[ac_num]["balance"]

    print("Account Name:", name)
    print("Account Number:", ac_num)
    print("Current Balance:", balance)

check_balance()


# 5. 🗂️ View All Accounts

def view_all_accounts():
    if not acs:
        print("No accounts found. It's a ghost town here 👻.")
        return

    print("----All EbenBank Accounts ---")
    for ac_num, details in acs.items():
        print("Account Number:", ac_num)
        print("Account Name:", details["name"])
        print("Balance:", details["balance"])
        print("-----------------------------")

view_all_accounts()

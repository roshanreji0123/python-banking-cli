from database.storage import (
    create_account,
    load_account_by_phone_and_pin,
    record_transaction
)
from models.bank_account import BankAccount


def header():
    print("\n" + "=" * 70)
    print("🏦  W O R L D   B A N K   S Y S T E M".center(70))
    print("=" * 70)


def menu():
    print("""
1️⃣  Create Account
2️⃣  Check Balance
3️⃣  Withdraw Money
4️⃣  Deposit Money
5️⃣  Exit
""")


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("❌ Input cannot be empty.")


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Please enter a valid number.")


header()

while True:
    menu()
    choice = input("👉 Enter your choice: ").strip()

    # ---- CREATE ACCOUNT ----
    if choice == "1":
        print("\n🆕 CREATE ACCOUNT")
        name = get_non_empty("Enter name: ")
        phone = get_non_empty("Enter phone number: ")
        pin = get_non_empty("Set PIN: ")
        opening_balance = get_float("Opening balance (0 if none): ")

        success, account_id = create_account(name, phone, pin, opening_balance)

        if success:
            print(f"\n✅ Account created successfully!")
            print(f"📌 Account ID: {account_id}")

            if opening_balance > 0:
                record_transaction(
                    opening_balance,
                    account_id,
                    opening_balance,
                    "CREDIT"
                )
        else:
            print("❌ Account creation failed.")

    # ---- CHECK BALANCE ----
    elif choice == "2":
        print("\n💰 CHECK BALANCE")
        phone = get_non_empty("Enter phone number: ")
        pin = get_non_empty("Enter PIN: ")

        account = load_account_by_phone_and_pin(phone, pin)

        if account:
            print(f"\n✅ Current Balance: ₹{account.check_balance():.2f}")
        else:
            print("❌ Authentication failed.")

    # ---- WITHDRAW ----
    elif choice == "3":
        print("\n💸 WITHDRAW MONEY")
        phone = get_non_empty("Enter phone number: ")
        pin = get_non_empty("Enter PIN: ")

        account = load_account_by_phone_and_pin(phone, pin)

        if account:
            amount = get_float("Enter withdrawal amount: ")
            try:
                new_balance = account.withdraw(amount)
                record_transaction(
                    new_balance,
                    account.account_id,
                    amount,
                    "DEBIT"
                )
                print(f"✅ Withdrawal successful. New balance: ₹{new_balance:.2f}")
            except ValueError as e:
                print(f"❌ {e}")
        else:
            print("❌ Authentication failed.")

    # ---- DEPOSIT ----
    elif choice == "4":
        print("\n💵 DEPOSIT MONEY")
        phone = get_non_empty("Enter phone number: ")
        pin = get_non_empty("Enter PIN: ")

        account = load_account_by_phone_and_pin(phone, pin)

        if account:
            amount = get_float("Enter deposit amount: ")
            new_balance = account.deposit(amount)
            record_transaction(
                new_balance,
                account.account_id,
                amount,
                "CREDIT"
            )
            print(f"✅ Deposit successful. New balance: ₹{new_balance:.2f}")
        else:
            print("❌ Authentication failed.")

    # ---- EXIT ----
    elif choice == "5":
        print("\n🙏 Thank you for banking with us. Visit again!")
        break

    else:
        print("❌ Invalid choice. Please select 1-5.")

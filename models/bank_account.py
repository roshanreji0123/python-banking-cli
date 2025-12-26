class BankAccount:
    def __init__(self, account_id,  banking_name, phone_no, bank_balance):
        self.account_id = account_id
        self.banking_name = banking_name
        self.phone_no = phone_no
        self.bank_balance = bank_balance

    def check_balance(self):
        return self.bank_balance

    def deposit(self, amount):
        self.bank_balance += amount
        return self.bank_balance

    def withdraw(self, amount):
        if amount > self.bank_balance:
            raise ValueError("Insufficient balance")
        self.bank_balance -= amount
        return self.bank_balance
    

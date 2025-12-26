import json,os,hashlib
from models.bank_account import BankAccount
from security.authentication import hash_pin,verify_pin
#bank account
FILENAME_BANK="bank_info.json"
FILENAME="transactions.json"

"""ACCOUNT CREATION"""
def load_all():
    data={}
    with open(FILENAME_BANK,'r') as f:
        data=json.load(f)
        return data
    

def create_account(name, phone_no, pin, opening_balance):
    bank_data = {}

    if os.path.exists(FILENAME_BANK):
        with open(FILENAME_BANK, "r") as f:
            try:
                bank_data = json.load(f)
            except json.JSONDecodeError:
                bank_data = {}

    #id generation
    if bank_data:
        customer_id = str(max(map(int, bank_data.keys())) + 1)
    else:
        customer_id = "1"

    # security salt
    salt = os.urandom(16)
    pin_hash = hash_pin(pin, salt)

    bank_data[customer_id] = {
        "banking_name": name,
        "phone_no": phone_no,
        "pin_salt": salt.hex(),     
        "pin_hash": pin_hash,
        "bank_balance": opening_balance
    }

    with open(FILENAME_BANK, "w") as f:
        json.dump(bank_data, f, indent=4)
        return True,customer_id
    return False,None

    




def load_account_by_phone_and_pin(phone_no, pin):
    bank_data = load_all()

    for account_id, record in bank_data.items():
        if record["phone_no"] == phone_no:
            salt = bytes.fromhex(record["pin_salt"])
            stored_hash = record["pin_hash"]

            if not verify_pin(salt, stored_hash, pin):
                return None

            return BankAccount(
                account_id=account_id,
                banking_name=record["banking_name"],
                phone_no=record["phone_no"],
                bank_balance=record["bank_balance"]
            )

    return None

"""TRANSACTIONS"""
def record_transaction(balance, account_id, amount, type):
    bank = {}
    update = False

    try:
        with open(FILENAME_BANK, 'r') as f:
            bank = json.load(f)

        for id, details in bank.items():
            if id == account_id:
                details['bank_balance'] = balance
                update = True
                break

        if update:
            with open(FILENAME_BANK, 'w') as f:
                json.dump(bank, f, indent=4)
        else:
            print("ACCOUNT NOT FOUND")
            return

    except Exception as e:
        print("ERROR ON BANK LOAD:", e)
        return

    # ---- Transaction recording ----

    transactions = {}
    entry = {"amount": amount, "type": type}

    try:
        with open(FILENAME, 'r') as f:
            transactions = json.load(f)
    except json.JSONDecodeError:
        transactions = {}

    if account_id not in transactions:
        transactions[account_id] = []

    transactions[account_id].append(entry)

    try:
        with open(FILENAME, 'w') as f:
            json.dump(transactions, f, indent=4)
        print("TRANSACTION SUCCESSFUL!!!")
    except Exception as e:
        print("ERROR ON TRANSACTION:", e)

    

    

        


        
        
    









        
        
       
   

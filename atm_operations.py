account= {
    "balance": 0.0,
    "statement": []
}

def display_balance():
    return f" current balance: {account['balance']:.2f}"

def deposit_money(amount):
    if amount<=0:
        return "invalid amount!"
    account["balance"]+=amount
    account["statement"].append(f"deposited: {amount:.2f}")
    return f"{amount:.2f} deposited sucessfully!"

def withdraw_money(amount):
    if amount<=0:
        return "invalid amount!"
    if amount>account["balance"]:
        return "insufficient balance!"
    account["balance"]-=amount
    account["statement"].append(f"withdrew: {amount:.2f}")
    return f"{amount:.2f} withdrwan sucessfully."

def get_statement():
    return account["statement"]


# Requirements
# 1. Calculate the final balance change for each user.
# 2. Calculate the total deposited and withdrawn amounts.
# 3. Find the user with the highest net balance.
# 4. Find users whose total withdrawals exceed their total deposits.
# 5. Identify duplicate transaction IDs.
# 6. Allow filtering transactions by user and transaction type.

# Additional constraints
# - Don't modify the original transaction list.
# - Your functions should work with any valid transaction list, not just the example.
# - Handle invalid transactions appropriately.
# - Avoid unnecessary nested loops.
# - Separate data processing from presentation.

# Bonus challenges
# - Add date filtering.
# - Allow sorting users by net balance.
# - Implement a transaction summary using a generator.


transactions = [
    {"id": 101, "user": "Alice", "amount": 250, "type": "deposit"},
    {"id": 102, "user": "Bob", "amount": 100, "type": "withdrawal"},
    {"id": 103, "user": "Alice", "amount": 50, "type": "withdrawal"},
    {"id": 104, "user": "Charlie", "amount": 400, "type": "deposit"},
    {"id": 105, "user": "Bob", "amount": 200, "type": "deposit"},
    {"id": 106, "user": "Alice", "amount": 100, "type": "deposit"},
]

def validator(transaction_list):
    
    t_list = transaction_list

    if not isinstance(t_list, (list, dict)):
        raise TypeError ("This transaction list is not valid")
    if len(t_list) == 0:
        raise ValueError ("Transaction list is Empty")
    if isinstance(t_list, dict):
        return list(t_list)
    return t_list

def find_duplicated(transaction_list):
    t_list = validator(transaction_list)

    # id_list = [transaction["id"] for transaction in t_list]
    # for transaction in t_list:
    #     if transaction["id"] in t_list:
    #         t_list.remove(ransaction)

def classify_transactions(validated_transaction_list):
    pass

def deposit(deposit_transaction):
    pass

def withdraw(withdraw_transaction):
    pass

def richest(balance):
    pass

def debtors(balance, withdraw_transaction):
    pass

def filter(transaction_list, person=None, type=None):
    pass
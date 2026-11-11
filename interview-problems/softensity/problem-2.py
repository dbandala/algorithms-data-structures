# transactions = [
#     {"transaction_id": "T101", "customer_id": "C1", "amount": 500},
#     {"transaction_id": "T102", "customer_id": "C2", "amount": 300},
#     {"transaction_id": "T101", "customer_id": "C1", "amount": 500},
#     {"transaction_id": "T103", "customer_id": "C3", "amount": 700},
#     {"transaction_id": "T102", "customer_id": "C2", "amount": 300},
#     {"transaction_id": "T104", "customer_id": "C4", "amount": 200}
# ]
 

def find_unique(transactions):
    seen = set()
    unique_transactions = []
    for transaction in transactions:
        if transaction["transaction_id"] not in seen:
            seen.add(transaction["transaction_id"])
            unique_transactions.append(transaction)
    return unique_transactions
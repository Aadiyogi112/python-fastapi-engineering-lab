import copy


transactions = [
    {"id": 101, "amount": 500, "category": "Food"},
    {"id": 102, "amount": 1500, "category": "Travel"},
    {"id": 103, "amount": 2000, "category": "Shopping"},
    {"id": 104, "amount": 300, "category": "Food"},
    {"id": 105, "amount": 1200, "category": "Travel"},
]

# 1. Calculate the total transaction amount.
total_amount = sum(transaction["amount"] for transaction in transactions)

# 2. Extract unique categories while preserving their original order.
unique_categories = []
seen_categories = set()

for transaction in transactions:
    category = transaction["category"]
    if category not in seen_categories:
        unique_categories.append(category)
        seen_categories.add(category)

# 3. Filter transactions above 1000 using a list comprehension.
transactions_above_1000 = [
    transaction for transaction in transactions if transaction["amount"] > 1000
]

# 4. Create a dictionary keyed by transaction ID.
transactions_by_id = {transaction["id"]: transaction for transaction in transactions}

# 5. Calculate total spending per category using a dictionary and a loop.
spending_by_category = {}

for transaction in transactions:
    category = transaction["category"]
    amount = transaction["amount"]
    spending_by_category[category] = spending_by_category.get(category, 0) + amount

# 6. Modify a deep copy without changing the original transactions.
transactions_copy = copy.deepcopy(transactions)
transactions_copy[0]["amount"] = 999


print("Total amount:", total_amount)
print("Unique categories:", unique_categories)
print("Transactions above 1000:", transactions_above_1000)
print("Transactions by ID:", transactions_by_id)
print("Spending by category:", spending_by_category)
print("Original first transaction:", transactions[0])
print("Modified copied transaction:", transactions_copy[0])

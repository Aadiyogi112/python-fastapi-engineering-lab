# amounts = [100, 500, 1500, 2000]

# doubled = [amount * 2 for amount in amounts]

# high = [amount for amount in amounts if amount > 1000]

# result = [amount * 2 for amount in amounts if amount > 1000]

# print(doubled)
# print(high)
# print(result)


amounts = [200, 1500, 800, 2500, 100, 1200]

all_above_1000 = [amount for amount in amounts if amount > 1000]
double_each = [amount * 2 for amount in amounts]
filter_discount = [amount - amount * 0.10 for amount in amounts if amount > 1000]


print(all_above_1000)
print(double_each)
print(filter_discount)


transactions = [
    {"id": 101, "amount": 500},
    {"id": 102, "amount": 1500},
    {"id": 103, "amount": 2000},
    {"id": 104, "amount": 300},
]

transaction_map = {
    transaction["id"]: transaction["amount"] for transaction in transactions
}

high_value_transactions = {
    transac["id"]: transac["amount"]
    for transac in transactions
    if transac["amount"] > 1000
}

discount_transactions = {
    transac["id"]: transac["amount"]*0.90
    for transac in transactions

}



print(transaction_map)
print(high_value_transactions)
print(transaction_map[103])
print(discount_transactions)

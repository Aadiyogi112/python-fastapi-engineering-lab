# these are like lists BUT cannot replace, add or remove anything after creation


transaction=(101,500,"Food")

print(transaction[0])
print(transaction[-1])

transaction_id, amount, category =transaction
print(transaction_id, amount, category)

single_element=(102,)
print(type(single_element), single_element)

# transaction[0]=102


transaction_2 = (101, ["Food", "Travel"])

transaction_2[1].append("Shopping")

print(transaction_2)
# (101, ['Food', 'Travel', 'Shopping'])
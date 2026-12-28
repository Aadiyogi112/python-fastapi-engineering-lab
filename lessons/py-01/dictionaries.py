# A dictionary is a mutable, insertion-ordered collection of key-value pairs with unique, hashable keys.


# transaction={
#     "id":101,
#     "amount":500,
#     "category": "Food",
#     "completed": True
# }

# print(transaction["amount"])
# print(transaction.get("category"))


# for key, value in transaction.items():
#     print(key, value)


pharmacy_details={
    "pharmacy_id":1120,
    "pharmacy_name":"Northwell Health location",
    "location":"New York",
    "availability":["Mon", "Tue", "Fri"]
}    

pharmacy_details["phone_number"]="22-222-423"

print(pharmacy_details.get("address","Key Not Available"))
del pharmacy_details["phone_number"]

pharmacy_details["availability"] = ["Mon", "Wed", "Wed"]
pharmacy_details["availability"].append("Sat")

print(pharmacy_details)


for key, value in pharmacy_details.items():
    print(key, value)

print(len(pharmacy_details))
# a unique, unordered, mutable, collection of hashable elements


pharmacy_a={"Aspirin", "Vitamin D", "Paracetamol"}
pharmacy_b={"Vitamin D", "Paracetamol", "Ibuprofen"}

print( pharmacy_a | pharmacy_b )
print( pharmacy_a & pharmacy_b )
print( pharmacy_a - pharmacy_b )
pharmacy_a.add("PCM")
print(pharmacy_a)
print("Aspirin" in pharmacy_b)

medicine_list={"Aspirin", "Vitamin D", "Paracetamol","Aspirin", "Vitamin D", "Paracetamol"}
unique_medicine_list= set(medicine_list)

print(unique_medicine_list)

# approach 1

medicine_ids=[102,101,102,103,105,104,104,103]

unique_ids=list(dict.fromkeys(medicine_ids))

print(unique_ids)

# approach 2

medicine_ids_unique=[] # directly yaha check karenge to complexity badh jayegi O(n)
seen=set() # yaha par hashing ki wajah se lookup faster hoga. O(1)

for medicine_id in medicine_ids:
    if medicine_id not in seen:
        seen.add(medicine_id)
        medicine_ids_unique.append(medicine_id)

print(medicine_ids_unique)


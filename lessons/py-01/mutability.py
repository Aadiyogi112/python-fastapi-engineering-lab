import copy

a=100
b=a

a=200

print(a)
print(b)


original1 = {
    "name": "Pharmacy A",
    "medicines": ["Aspirin", "Vitamin D"]
}

original2 = {
    "name": "Pharmacy A",
    "medicines": ["Aspirin", "Vitamin D"]
}

shallow = original1.copy()
shallow["name"] = "Pharmacy B"
shallow["medicines"].append("PCM")

print(original1)
print("shallow Copy",shallow)

deep = copy.deepcopy(original2)

deep["name"]="Pharmacy B"
deep["medicines"].append("PCM")

print(original2)
print("Deep Copy",deep)


pharmacy_dict = {
    "name": "Pharmacy A",
    "medicines": ["Aspirin", "Vitamin D", "Amoxycillin"]
}

reference_assign=pharmacy_dict
shallow_copy=pharmacy_dict.copy()
deep_copy=copy.deepcopy(pharmacy_dict)

pharmacy_dict["medicines"].append("PCM")

print("Reference", reference_assign)
print("Shallow", shallow_copy)
print("Deep", deep_copy)
print("Original", pharmacy_dict)


print(pharmacy_dict is reference_assign)  # True
print(pharmacy_dict is shallow_copy)      # False
print(pharmacy_dict == shallow_copy)      # True
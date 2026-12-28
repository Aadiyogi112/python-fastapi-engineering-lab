amounts =[500,200,800,100,500]


amounts.append(600)
amounts.insert(2,300) #insert at index 2
amounts.remove(500)
print(amounts[-3:]) # print the last three values

amounts.sort(reverse=True) #sort in descending order

print(amounts)

# sum=0

# for items in amounts:
#     sum=sum+items

# print(sum)

print(sum(amounts))
print(min(amounts))
print(max(amounts))
print(len(amounts))


# sort() vs sorted()


amounts = [500, 200, 800, 100]

new_amounts = sorted(amounts)

print(amounts)      # [500, 200, 800, 100]
print(new_amounts)  # [100, 200, 500, 800]

amounts.sort()

print(amounts)      # [100, 200, 500, 800]

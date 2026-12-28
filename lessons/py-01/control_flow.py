amounts = [200, 1500, 800, 2500, 100, 1200]

high = 0
med = 0
low = 0

for index, amount in enumerate(amounts):
    if amount > 1000:
        high += 1
    elif 500 <= amount <= 1000:
        med += 1
    else:
        low += 1


print("High", high)
print("Medium", med)
print("Low", low)

a = float(input("Enter the price of buying the item:"))
b = float(input("Enter the selling price of the item:"))
if a>b:
    print("There is a loss of:", a-b)
else:
    print("There is a profit of:", b-a)
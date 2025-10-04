
row = int(input("Enter the number of rows you want as a pattern: "))

for i in range(1, row + 1):
    print(" " * (row - i), end="")  
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
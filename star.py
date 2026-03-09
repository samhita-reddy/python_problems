n = int(input("Enter a number: "))

for i in range(1, n + 1):
    if i == 1 or i == n:  # First or last row
        print("*" * n)
    else:  # Middle rows
        print("*" + " " * (n - 2) + "*")
        

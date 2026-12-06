n = int(input("Enter number: "))
for i in range(1, n + 1):
    # Spaces
    for j in range(n - i):
        print("  ", end="")

    # Alphabets
    for j in range(n - i + 1, n + 1):
        print(chr(64 + j), end=" ")

    print()

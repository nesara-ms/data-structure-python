n = int(input("Enter number of rows: "))
for i in range(1, n + 1):
    # Print spaces
    for j in range(n - i):
        print(" ", end=" ")

    # Print increasing alphabets
    for j in range(1, i + 1):
        print(chr(64 + j), end=" ")

    # Print decreasing alphabets
    for j in range(i - 1, 0, -1):
        print(chr(64 + j), end=" ")

    print()

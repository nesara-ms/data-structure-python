ch = int(input("Enter number: "))
for i in range(1, ch + 1):
    for char in range(65, 65 + i):
        print(chr(char), end=" ")
    print()
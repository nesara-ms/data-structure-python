ch = int(input("Enter number: "))
for i in range(0, ch+1):
    for char in range(65, 65 + ch - i):
        print(chr(char), end=" ")
    print()
n = int(input("Enter number: "))
for i in range(1, n + 1):
    #numbers
    for j in range(1, i + 1):
        print(j, end=" ")
    #spaces
    for k in range(2*(n-i)):
        print(" ", end=" ")
    #numbers
    for j in range(i-0, 0, -1):
        print(j, end=" ")
    print()
    
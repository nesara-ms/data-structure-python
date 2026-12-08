n = int(input("Enter number: "))
size = 2 * n + 1
mid = size // 2
for i in range(size):
    for j in range(size):
        if abs(i - mid) + abs(j - mid) < n - 1:
            print(" ", end="")
        else:
            print("*", end="")
    print()


n = int(input("Enter the number: "))
for i in range(0, 2*n-1):
    for j in range(0, 2*n-1):
        top = i 
        left = j
        right = (2*n-2) - j
        bottom = (2*n-2) - i
        min_distance = min(top, left, right, bottom)
        print(n - min_distance, end=" ")
    print()
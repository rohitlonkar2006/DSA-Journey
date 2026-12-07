def hallow_traingle(n):
    for i in range(n):
        for i in range(2*n-i):
            print(" ", end = "")
        for i in range(2*i-1):
            print("*",end="")
        print()

print(hallow_traingle(5))
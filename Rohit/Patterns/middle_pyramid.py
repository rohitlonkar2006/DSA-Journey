def middle_pyramids(n):
    for i in range(n):
        for j in range(n-i-1):
            print(" ", end="")

        for k in range(2*i+1):
            print("*", end="")

        print()

print(middle_pyramids(5))
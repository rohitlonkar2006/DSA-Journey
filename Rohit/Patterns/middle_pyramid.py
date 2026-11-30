def middle_pyramids(n):
    for i in range(n):
        for j in range(n-i):
            print(" ",end = "")
        for m in range(i):
            print("*",end = "")
        print()
    
print(middle_pyramids(4))

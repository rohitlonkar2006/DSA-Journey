def middle_pyramids(n):
    for i in range(0,n):
        for j in range(0,i):
            for k in range(0,n-i):
                print(" ",end = "")
            print("*",end = "")
        print("")

print(middle_pyramids(5))

def hallow_traingle(n):
    for i in range(n):
        for j in range(2*n-i):
            print(" ", end = "")
        for k in range(2*i+1):
            print("*",end="")
        print()
    #Inverted
    for m in range(n):
        for j in range(n+i*2):
            print(" ",end="")
        for k in range(2*i-1):
            print("*",end="")
        print( )

print(hallow_traingle(4))
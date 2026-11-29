def middle_pyramids(n):
    for i in range(n):
        spaces = n*i-2
        for j in range(spaces):
            print("*",end = "")
        print()
    
print(middle_pyramids(4))
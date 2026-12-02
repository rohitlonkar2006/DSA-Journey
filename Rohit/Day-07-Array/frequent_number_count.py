def frequent_number(marks):
    count = [0] * 101
    for m in marks:
        count[m] += 1
        
    print(count)
    
    best_mark = 0
    for mark in range(101):
        if count[mark] > count[best_mark]:
            best_mark = mark
    
    
    return best_mark

print(frequent_number([70,85,70,90,70,85]))

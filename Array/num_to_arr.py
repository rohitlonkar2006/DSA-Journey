def number_to_array(n):
    ls = []
    for i in str(n):
        ls.append(int(i))
    return ls

print(number_to_array(777))
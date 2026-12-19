alphabets = "abcdefghijklmnopqrstuvwxyz"

def shift(s, k):
    shifted = []
    for ch in s:
        position = alphabets.find(ch)
        new_pos = (position + k) % 26
        shifted += alphabets[new_pos]
    return "".join(shifted)

print(shift("abc",10))
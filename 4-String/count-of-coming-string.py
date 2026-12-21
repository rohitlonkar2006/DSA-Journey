def count_of(inp1):
    if not inp1:
        return ""

    counts = []
    curr = inp1[0]
    count = 1

    for i in range(1, len(inp1)):
        if inp1[i] == curr:
            count += 1
        else:
            counts.append(f"{curr}{count}")
            curr = inp1[i]
            count = 1

    # Add the last group once the loop finishes
    counts.append(f"{curr}{count}")
    return "".join(counts)


print(count_of("aaabbaaccc"))  # a3b2a2c3
print(count_of("aabbaaccc"))   # a2b2a2c3

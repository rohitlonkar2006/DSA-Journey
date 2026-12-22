# third = [30,None]
# second = [20,third]
# first = [10,second]
# head = first

# print(head)
# print(head[1][1][0])
# print(head[1][0])
# print(head[0])

class Node():
    def __init__(self,value):
        self.value = value
        self.next = None

a = Node(10)
b = Node(20)
c = Node(30)

a.next = b
b.next = c
head = a

# print(head.value,head.next.value,head.next.next.value)

# current = head
# while current is not None:
#     print(current.value)
#     current = current.next

def print_list(head):
    current = head
    parts = []
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    parts.append("None")
    return "--->".join(parts)

# print(print_list(head))


def find_list(head, item):
    current = head
    idx = 0
    while current is not None:
        if str(current.value) == str(item):
            return f"Found at index {idx}"
        current = current.next
        idx += 1

    return "Not Exists"

print(find_list(head, '90'))
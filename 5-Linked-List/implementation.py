# third = [30,None]
# second = [20,third]
# first = [10,second]
# head = first

# print(head)
# print(head[1][1][0])
# print(head[1][0])
# print(head[0])

class Node():
    def __init__(self,value,name):
        self.value = value
        self.name = name
        self.next = None

a = Node(10,'a')
b = Node(20,'b')
c = Node(30,'c')
d = Node(40,'d')

a.next = b
b.next = c
c.next = d
d.next = None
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

# print(find_list(head, '90'))

def list_len(head):
    current = head
    parts = []
    length = 0
    while current is not None:
        # parts.append(str(current.value))
        current = current.next
        length += 1

    # parts.append("None")
    return length

# print(list_len(head))


def get_value(head, node):
    current = head
    while current is not None:
        if str(current.name) == node:
            return f"The Value At Node:{node} Is:{current.value}"
        current = current.next

    return "Node Not Exists"

print(get_value(head,'b'))

class Node():
    def __init__(self,value):
        self.value = value
        self.next = None

a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)

a.next = b
b.next = c
c.next = d
d.next = None
head = a


def reverse_linked_list(head):
    new_head = None
    current = head
    while current is not None:
        node = Node(current.value)
        node.next = new_head
        new_head = node
        current = current.next
    return new_head

def print_list(head):
    current = head
    parts = []
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    parts.append("None")
    return "--->".join(parts)


# print(print_list(reverse_linked_list(head)))

def reverse(head):
    prev = None
    current = head
    while current is not None:
        new_node = current.next
        current.next = prev
        prev = current
        current = new_node
    return prev

print(print_list(reverse(head)))


# Assignment ===> Solve this with Recursion

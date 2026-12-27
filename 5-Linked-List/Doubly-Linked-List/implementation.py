class DNode():
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

class DoublyLinkedList():
    def __init__(self):
        self.head = None
        self.tail = None

a, b, c = DNode(10), DNode(20), DNode(30)

a.next = b
b.prev = a

b.next = c
c.prev = b

dll = DoublyLinkedList()
dll.head = a
dll.tail = c

def print_forward(dll):
    parts = []
    current = dll.head
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    parts.append("None")
    return "--->".join(parts) if parts else "empty"

# print(print_forward(dll))

def print_backward(dll):
    parts = []
    current = dll.tail
    while current is not None:
        parts.append(str(current.value))
        current = current.prev 
    parts.append("None")
    return "<---".join(parts) if parts else "Empty"

# print(print_backward(dll))


def add_at_end(dll, value):
    node = DNode(value)

    if dll.tail is None:
        dll.head = node
        dll.tail = node
        return

    node.prev = dll.tail
    dll.tail.next = node
    dll.tail = node
    
# add_at_end(dll,40)
# print(print_forward(dll))
# print(print_backward(dll))

def add_at_head(dll, value):
    node = DNode(value)
    if dll.head is None:
        dll.head = node
        dll.tail = node
        return

    node.next = dll.head
    dll.head.prev = node
    dll.head = node

# add_at_head(dll,5)
# print(print_forward(dll))
# print(print_backward(dll))

def insert_at(dll,index, value):
    new_node = DNode(value)
    if index == 0:
        return add_at_head(dll,value)
    for steps in range(index-1):
        dll.next = new_node
        new_node.prev = 
class DNode():
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

class DoublyLinkedList():
    def __init__(self):
        self.head = None
        self.tail = None

a, b, c = DNode(10), DNode(20), DNode(40)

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

def insert_at(dll,node, value):
    new_node = DNode(value)

    new_node.prev = node
    new_node.next = node.next
    new_node.next.prev = new_node
    node.next = new_node

# print(print_forward(dll))
# insert_at(dll,b,30)
# print(print_forward(dll))


def remove_end(dll):
    if dll.head is None:
        return dll.head
    
    if dll.head is dll.tail:
        dll.head = None
        dll.tail = None
        return 

    dll.tail = dll.tail.prev
    dll.tail.next = None

# print(print_forward(dll))
# remove_end(dll)
# print(print_forward(dll)) 

def remove_head(dll):
    if dll.head is None:
        return None

    dll.head = dll.head.next
    dll.head.prev = None

# print(print_forward(dll))
# remove_head(dll)
# print(print_forward(dll)) 

def remove_at(dll,node):
    if node is dll.head:
        return remove_head(dll)

    if node is dll.tail:
        return remove_end(dll)

    node.prev.next = node.next
    node.next.prev = node.prev 
    
print(print_forward(dll))
remove_at(dll,b)
print(print_forward(dll)) 
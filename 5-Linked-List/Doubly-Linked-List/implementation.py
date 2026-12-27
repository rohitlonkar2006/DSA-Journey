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

print(print_forward(dll))

def print_backward(dll):
    parts = []
    current = dll.tail
    while current is not None:
        parts.append(str(current.value))
        current = current.prev 
    parts.append("None")
    return "<---".join(parts) if parts else "Empty"

print(print_backward(dll))
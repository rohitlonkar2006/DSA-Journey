class Node():

    def __init__(self,value):
        self.value = value
        self.next = None

a = Node(10)
b = Node(20)
c = Node(30)

a.next = b
b.next = c
c.next = None
head = a

def add_at_head(head,value):
    node = Node(90)
    node.next = head
    return node 

# head = add_at_head(head,69)

def Linked_list(head):
    current = head
    parts = []
    while current is not None:
        parts.append(str(current.value))
        current = current.next

    parts.append("None")
    return "--->".join(parts)

# print(Linked_list(head))


def insert_between(node,value):
    new_node = Node(value)
    new_node.next = node.next
    node.next = new_node

# insert_between(head.next,50)


def insert_at_end(head,value):
    new_node = Node(value)

    if head is None:
        return new_node

    current = head
    while current.next is not None:
        current = current.next 

    current.next = new_node
    return head

insert_at_end(head,50)
print(Linked_list(head))
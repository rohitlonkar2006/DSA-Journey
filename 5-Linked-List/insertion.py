class Node():

    def __init__(self,value):
        self.value = value
        self.next = None

a = Node(10)
b = Node(20)
d = Node(40)

a.next = b
b.next = d
d.next = None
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

# insert_at_end(head,50)
# print(Linked_list(head))

def insert_at_index(head,index,value):
    if index == 0:
        return add_at_head(head,value)
    current = head
    for steps in range(index-1):
        if current is None:
            raise IndexError("The Index Is Out Of Bound!")
        current = current.next

    if current is None:
        raise IndexError("The Index Is Out Of Bound!")

    insert_between(current,value)
    return head

# print(Linked_list(head))
# head = insert_at_index(head,5,30)
# print(Linked_list(head))

def remove_at(head,index):
    if head is None:
        raise IndexError("Index Out Of Bound!")
    
    if index == 0:
        return head.next

    current = head
    for steps in range(index-1):
        if current is None:
            raise IndexError("Index Out Of Range!")
        current = current.next

    if current.next is None:
        raise IndexError("Index Out Of Range!")

    current.next = current.next.next
    return head

print(Linked_list(head))
head = remove_at(head,2)
head = insert_at_index(head,2,30)
print(Linked_list(head))

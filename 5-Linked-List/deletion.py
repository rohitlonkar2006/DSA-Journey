class Node():
    def __init__(self,value):
        self.value = value
        self.next = None

a = Node(10)
b = Node(20)
c = Node(30)
d = Node(40)

a.next = b
b.next = c
c.next = d
d.next = None
head = a

def print_list(head):
    current = head
    parts = []
    while current is not None:
        parts.append(str(current.value))
        current = current.next
    parts.append('None')
    return "--->".join(parts)


#Deletion in head
def del_head(head):
    if head is None:
        return None
    return head.next

# Deletion in Between
def del_between(head):
    if head is None:
        return
    head.next = head.next.next
    return head
    

print(print_list(head))
head = del_head(head)
del_between(c)
print(print_list(head))


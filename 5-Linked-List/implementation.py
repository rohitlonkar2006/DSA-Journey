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

current = head
while current is not None:
    print(current.value)
    current = current.next


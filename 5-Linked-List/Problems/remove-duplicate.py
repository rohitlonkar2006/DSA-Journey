class Node():
    def __init__(self,value):
        self.value = value
        self.next = None

a = Node(1)
b = Node(1)


a.next = b
b.next = None
head = a

# Tc= O(n), SC = O(n)
def delete_duplicates(head):
    new_head = None
    new_tail = None
    current = head

    while current is not None:
        if new_tail is None or new_tail.value != current.value :
            node = Node(current.value)

            if new_head is None:
                new_head = node

            else:
                new_tail.next = node
                
            new_tail = node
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


# head = delete_duplicates(head)
# print(print_list(head))

# Tc= O(n), SC = O(1)
def remove_duplicate(head):
    current = head

    while current is not None and current.next is not None:
        if current.value == current.next.value:
            current.next = current.next.next

        else:
            current = current.next
    return head

# remove_duplicate(head)
# print(print_list(head))

def remove_target(head,target):
    dummy = Node(0)
    dummy.next = head
    current = dummy

    while current is not None and current.next is not None:
        if current.next.value == target:
            current.next = current.next.next
        else:
            current = current.next

    return dummy.next

# print(print_list(remove_target(head,1)))


def deleteDuplicates(head):
    dummy = Node(0)
    dummy.next = head
    current = dummy.next
    prev = dummy
    while current is not None and current.next is not None:
        if current.value == current.next.value and current.next is not None:
            duplicate_value = current.value
            while current is not None and current.value == duplicate_value:
                current = current.next
            prev.next = current
        else:
            prev = current
            current = current.next
    return dummy.next

# print(print_list(deleteDuplicates(head)))
print(print_list(head))
print(print_list(deleteDuplicates(head)))
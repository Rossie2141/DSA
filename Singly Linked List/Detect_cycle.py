class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def insert_at_end(head, data):
    new = Node(data)

    if head is None:
        return new

    temp = head
    while temp.next:
        temp = temp.next

    temp.next = new
    return head


def delete_first_occurrence(head, data):
    if head is None:
        return None

    if head.data == data:
        return head.next

    prev = None
    temp = head

    while temp and temp.data != data:
        prev = temp
        temp = temp.next

    if temp is None:
        print("Element not found")
        return head

    prev.next = temp.next
    return head


def find_middle(head):
    if head is None:
        return None

    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow.data


def reverse(head):
    prev = None
    curr = head

    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev


def printList(head):
    if head is None:
        print("Empty List")
        return

    temp = head
    while temp:
        print(temp.data, end="")
        if temp.next:
            print(" -> ", end="")
        temp = temp.next
    print()


def create_cycle(head, pos):
    if head is None or pos == -1:
        return head

    temp = head
    cycle_node = None
    index = 0

    while temp.next:
        if index == pos:
            cycle_node = temp
        temp = temp.next
        index += 1

    if index == pos:
        cycle_node = temp

    temp.next = cycle_node
    return head


def has_cycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


head = None

for i in [1, 2, 3, 4, 5]:
    head = insert_at_end(head, i)

print("Original List:")
printList(head)

print("Middle:", find_middle(head))

head = delete_first_occurrence(head, 3)

print("After deleting 3:")
printList(head)

head = reverse(head)

print("Reversed List:")
printList(head)

head = None

for i in [10, 20, 30, 40, 50]:
    head = insert_at_end(head, i)

create_cycle(head, 1)

print("Cycle Present:", has_cycle(head))
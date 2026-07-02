class Node:
    def __init__(self, data):
        self.data=data
        self.next=None


def insert_at_end(head,data):
    new=Node(data)
    if not head:
        return new
    temp=head
    while temp.next:
        temp=temp.next
    temp.next=new
    return head
 
def delete_first_occurance(head, data):
    if not head:
        return "Empty List"
    temp=head
    prev=None
    while temp.data!=data:
        prev=temp
        temp=temp.next
    prev.next=temp.next
    return head

def find_middle(head):
    slow,fast=head,head
    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next
    return slow.data
    

def reverse(head):
    prev=None
    cur=head
    next=None
    if not head:
        return "Empty List"
    if not head.next:
        return "Only single Node"
    while cur:
        next=cur.next
        cur.next=prev
        prev=cur
        cur=next
    return prev
    

def printList(head):
    while head.next:
        print(head.data,end="->")
        head=head.next
    print(head.data)

head=None
head=insert_at_end(head,1)
head=insert_at_end(head,2)
head=insert_at_end(head,3)
printList(head)
middle=find_middle(head)
print("middle:", middle)
head=delete_first_occurance(head,2)
printList(head)
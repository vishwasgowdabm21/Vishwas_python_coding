from common import Node,take_input_better,print_LL,insert_at_head
head=take_input_better()

def is_tail(head):
    if head is None:
        return True
    if head.next is None:
        return True
    return False

def delete_tail(head):
    if head is None or head.next is None:
        return None
    temp=head

    while temp.next.next is not None:
        temp=temp.next
    print("Data of Node we are deleteing", temp.next.data)
    temp.next=None
    return head
def delete_tail_recursively(head):
    if head is None or head.next is None:
        return None

    head.next=delete_tail_recursively(head.next)
    return head 

print_LL(head)
head=delete_tail_recursively(head)
print("After Deleteion")
print_LL(head)
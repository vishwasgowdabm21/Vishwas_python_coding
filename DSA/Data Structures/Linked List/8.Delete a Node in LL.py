from common import Node,take_input_better,print_LL,insert_at_head
head=take_input_better()

def delete_head(head):
    if head is None:
        return None
    newHead=head.next
    return newHead
print_LL(head)
head=delete_head(head)
print("After Deleteion")
print_LL(head)
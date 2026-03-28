from common import Node,take_input_better,print_LL,insert_at_head
head=take_input_better()

def delete_on_value(head,value):
    if head is None:
        return None
    if head.data==value:
        return head.next
    temp=head

    while(temp.next is not None and temp.next.data!=value):
        temp=temp.next

    nodetoBeDeleted = temp.next
    nodeAfterDeletedNoe = nodetoBeDeleted.next

    temp.next=nodeAfterDeletedNoe
    return head

value=int(input("Enter the Value"))
head=delete_on_value(head,value)
print_LL(head)
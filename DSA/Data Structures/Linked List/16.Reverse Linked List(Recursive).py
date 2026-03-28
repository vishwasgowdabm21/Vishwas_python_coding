from common import *
def reverse_LL(head):
    print_LL(head)

    if (head==None or head.next==None):
        return head
    
    smallLinkedList=reverse_LL(head.next)

    temp=smallLinkedList

    while(temp.next is not None):
        temp=temp.next
    temp.next=head
    head.next=None

    return smallLinkedList

def reverse_LL_better(head):
    print_LL(head)

    if (head==None or head.next==None):
        return head
    
    smallLinkedList=reverse_LL(head.next)

    tailofReversedList=head.next
    tailofReversedList.next=head
    head.next=None

    return smallLinkedList

def reverse_LL_iteration(head):
    print_LL(head)

    if (head==None or head.next==None):
        return head
    
    prev=None
    current=head

    while (current is not None):
        next_node=current.next
        current.next=prev
        prev=current
        current=next_node

    return prev



head=reverse_LL_iteration(createLLFromList([1,2,3,4,5,6]))
print_LL(head) 
from common import *


def middle(head):
    if head is None or head.next is None:
        return None
    
    slow=head
    fast=head

    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next

    return slow

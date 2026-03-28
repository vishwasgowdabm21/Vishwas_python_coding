from common import *

def lengthOfLL(head):
    temp = head
    ans = 0

    while(temp!=None):
        temp = temp.next
        ans = ans + 1

    return ans


def middleoflist(head):
    if head is None or head.next is None:
        return head
    
    length=lengthOfLL(head)
    middle=length//2

    temp=head
    count=0

    while(count<middle):
        temp=temp.next
        count+=1

    return temp

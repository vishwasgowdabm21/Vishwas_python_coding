from common import Node,take_input_better,print_LL
head=take_input_better()
print_LL(head)

def insert_at_tail(head,data):
    newNode=Node(data)
    if(head is None):
        return newNode
    temp=head
    while(temp.next!=None):
        temp=temp.next
    temp.next=newNode

    return head
# head=insert_at_tail(head,100)
# print("After inserting at Tail ")
# print_LL(head)

def recursive_insert_at_tail(head,data):
    newNode=Node(data)
    if(head is None):
        return newNode
    if(head.next==None):
        # newNode=Node(data)
        head.next=newNode
        return head
    head.next=recursive_insert_at_tail(head.next,data)


head=insert_at_tail(head,100)
print("After inserting at Tail ")
print_LL(head)
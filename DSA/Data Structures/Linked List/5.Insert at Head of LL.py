from common import Node,take_input_better,print_LL

head=take_input_better()

print_LL(head)

def insert_at_head(head,data):
    newNode=Node(data)
    newNode.next=head
    head=newNode
    return head
data=int(input("head:"))
head=insert_at_head(head,data)
print("After the Insertion at HEAD position")
print_LL(head)
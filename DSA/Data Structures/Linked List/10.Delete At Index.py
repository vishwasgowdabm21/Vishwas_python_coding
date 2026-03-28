from common import Node,take_input_better,print_LL,insert_at_head
head=take_input_better()
def delete_in_index(head,index):
    if head==None:
        print("LL is Empty")
        return head
    if index==0:
        return head.next
    temp=head
    count=0

    while(temp is not None and count <index-1):
        temp=temp.next
        count+=1
    
    if temp is None:
        print("Out Of Bounds")
        return head
    
    nodetobedeleted=temp.next
    nodeAfterDeletedNode=nodetobedeleted.next

    temp.next=nodeAfterDeletedNode
    return head

def delete_in_index_recursively(head,index):
    if(head is None):
        print("Index is out of bounds")
        return None
    if index==0:
        return head.next

    head.next=delete_in_index_recursively(head.next,index-1)

    return head



index=int(input("Enter the Index in which u want to delete:"))
head=delete_in_index(head,index)
print_LL(head)

    
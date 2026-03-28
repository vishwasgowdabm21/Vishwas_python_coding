from common import Node,take_input_better,print_LL,insert_at_head
head=take_input_better()

def insert_at_index(head,data,index):
    if(index==0):
        return insert_at_head(head,data)
    
    newNode=Node(data)
    temp=head
    count=0
    while temp is not None and count<index-1:
        temp=temp.next
        count+=1
    if(temp is None):
        print("Index out of bounds,please check index")
        return head 
    newNode.next=temp.next
    temp.next=newNode
    return head


def insert_at_index_recursively(head,data,index):
    if(index==0):
        return insert_at_head(head,data)
    
    if(head is None):
        print("Index out of bounds,please check index")
        return head 
    head.next=insert_at_index_recursively(head.next,data,index-1)
    return head
a=int(input("Enter the number: "))
b=int(input("Enter the index: "))

head=insert_at_index_recursively(head,a,b)

print("After Inserting at index")
print_LL(head)
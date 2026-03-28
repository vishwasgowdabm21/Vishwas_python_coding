from common import Node,take_input,print_LL,insert_at_head
head=take_input()

def search_by_value(head,value):
    temp=head
    index=0
    while temp!=None:
        if(temp.data==value):
            return index
        temp=temp.next
        index+=1
    return "Not Found"

value=int(input("Enter The value you want to search"))
result=search_by_value(head,value) 
print_LL(head)
print(result)
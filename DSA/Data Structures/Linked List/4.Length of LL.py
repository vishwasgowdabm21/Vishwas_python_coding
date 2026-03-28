from common import Node,take_input_better,print_LL
def lengthOfLL(head):
    temp = head
    ans = 0

    while(temp!=None):
        temp = temp.next
        ans = ans + 1

    return ans


# headOfLL = take_input_better()

# length = lenthOfLL(headOfLL)
# print(length)


def lengthofLinkedListRecursive(head):
    if(head==None):
        return 0
    recursionAnswer=lengthofLinkedListRecursive(head.next)

    return 1+ recursionAnswer

headOfLL = take_input_better()
    
length=lengthofLinkedListRecursive(headOfLL)
print(length)


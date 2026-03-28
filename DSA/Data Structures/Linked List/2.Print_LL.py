class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

def print_LL(head):
    temp = head
    while temp != None:
        print(temp.data)
        temp = temp.next
    temp = head
    while temp != None:
        print(temp.data)
        temp = temp.next
    return  

# Create nodes
First = Node(1)
Second = Node(2)
Third = Node(3)

# Link them
First.next = Second
Second.next = Third

# Head of list
head = First

print_LL(head)

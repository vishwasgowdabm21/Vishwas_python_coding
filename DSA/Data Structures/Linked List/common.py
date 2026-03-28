class Node:
    def __init__(self,value):
        self.data = value
        self.next = None

def print_LL(head):
    temp = head
    while(temp!=None):
        print(temp.data,end="->")
        temp = temp.next

    print()
    return

# return a head to a newly created LL
def take_input():
    value = int(input("Enter the value of Node :- "))
    head = None
    
    while(value != -1):
        newNode = Node(value)
        if(head == None):
            head = newNode
        else:
            temp = head
            while(temp.next!=None):
                temp=temp.next
            
            temp.next = newNode
        
        value = int(input("Enter the value of Node :- "))
    
    return head

def take_input_better():
    head = None
    tail = None
    for value in [10,20,30,40,50]:   # no -1 needed here
        newNode = Node(value)#If want to manually give input use while
        if head is None:
            head = newNode
            tail = newNode
        else:
            tail.next = newNode
            tail = newNode
    return head



def createLLFromList(l1):
    # value = int(input("Enter the value of Node :- "))
    head = None
    tail = None
    for value in l1:
        newNode = Node(value)
        if(head == None):
            head = newNode
            tail = newNode
        else:
            tail.next = newNode
            tail = newNode
            
    return head

def createLLfromList(l1):
    head=None
    tail=None
    for value in l1:
        newNode=Node(value)
        if(head==None):
            head=newNode
            tail=newNode
        else:
            tail.next=newNode
            tail=newNode
    return head


def insert_at_head(head,data):
    newNode=Node(data)
    newNode.next=head
    head=newNode
    return head
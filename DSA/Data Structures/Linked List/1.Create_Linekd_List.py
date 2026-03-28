class Node:
    def __init__(self,value):
        self.value=value
        self.next=None
First=Node(1)
Second=Node(2)
Third=Node(3)

print(id(First),id(Second),id(Third))

First.next=Second
Second.next=Third

head=First

print(First.next.value)
print(First.next.next.value)


print(Third.next.data)
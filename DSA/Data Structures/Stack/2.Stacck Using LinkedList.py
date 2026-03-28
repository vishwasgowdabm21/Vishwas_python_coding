class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackUsingLL:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, data):
        newNode = Node(data)
        self.size += 1
        if self.head is None:
            self.head = newNode
            return f"Added {data} to the Stack"
        newNode.next = self.head
        self.head = newNode
        return f"Added {data} to the Stack"

    def top(self):
        if self.head is None or self.size == 0:
            return "Stack is Empty, no top elements"
        return self.head.data
    
    def pop(self):
        if self.head is None or self.size == 0:
            return "Stack is Empty, no elements to pop"
        dataAtTop = self.head.data
        self.head = self.head.next
        self.size -= 1
        return dataAtTop
    
    def get_size(self):
        return self.size
    
    def isEmpty(self):
        return self.size == 0
    

# ✅ Example usage
mystack = StackUsingLL()

print(mystack.isEmpty())      # True
print(mystack.push(10))
print(mystack.push(20))
print(mystack.push(30))
print(mystack.push(40))
print(mystack.isEmpty())      # False
print("Popped:", mystack.pop())
print("Popped:", mystack.pop())
print("Size:", mystack.get_size())
print("Top:", mystack.top())

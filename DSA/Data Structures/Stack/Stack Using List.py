class StackUsingList:
    def __init__(self):
        self.stack=[]
    def push(self,data):
        self.stack.append(data)
        print(f"Pushed {data} into Stack")

    def size(self):
        return len(self.stack)
    
    def is_empty(self):
        '''
        if (len(self.stack)==0):
            return True
        else:
            return False
        
        '''
        return len(self.stack)==0
    
    def top(self):
        if (self.is_empty()):
            print("Stack is empty,No top element")
        return self.stack[-1]
    
    def pop(self):
        if (self.is_empty()):
            print("Stack is empty, No elements to POP")
            return None
        return self.stack.pop()

mystack=StackUsingList()

print(mystack.is_empty())
print(mystack.push(1))
print(mystack.push(1))
print(mystack.push(1))
print(mystack.push(1))
print(mystack.is_empty())
print(mystack.pop())
print(mystack.pop())







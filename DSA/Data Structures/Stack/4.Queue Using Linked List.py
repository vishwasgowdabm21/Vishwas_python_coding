class Node:
    def __init__(self,value):
        self.data=value
        self.next=None


class QueuesUsingLL:
    def __init__(self):
        self.head=None
        self.tail=None
        self.len=0
    
    def size(self):
        return self.len
    
    def isEmpty(self):
        return self.size()==0
    
    def enqueue(self,data):
        newNode=Node(data)
        self.len+=1
        if (self.head==None):
            self.head=newNode
            self.tail=newNode
        else:
            self.tail.next=newNode
            self.tail=newNode
        return f" Added {data} to the Queue"
    def front(self):
        if self.isEmpty():
            print("Queue Empty")
        return self.head.data
    
    def dequeue(self):
        if(self.isEmpty()):
            print("Queue Empty")
            return 
        self.len-=1
        dataToBeReturned=self.head.data
        self.head=self.head.next
        if(self.head==None):
            self.tail=None
        return dataToBeReturned
    
q = QueuesUsingLL()

print(q.isEmpty())      # True
print(q.enqueue(10))
print(q.enqueue(20))
print(q.enqueue(30))
print(q.enqueue(40))
print(q.isEmpty())      # False
print("Dequeued:", q.dequeue())
print("Dequeued:", q.dequeue())
print("Size:", q.size())
print("Front:", q.front())
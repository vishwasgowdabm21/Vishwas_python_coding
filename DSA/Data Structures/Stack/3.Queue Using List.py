class QueueUsingList:
    def __init__(self):
        self.__queue=[]

    def size(self):
        return len(self.__queue)
    
    def isempty(self):
        return self.size()==0
    
    def enqueue(self, data):
        self.__queue.append(data)
        return f"We have added {data} to the Queue"
    
    def front(self):
        if self.size()==0:
            print("Queue is Empty, cannot show Front")
            return None
        return self.__queue[0]
    
    def deque(self):
        if self.size()==0:
            print("Queue is Empty, cannot dequeue")
            return None
        return self.__queue.pop(0)


# ----------------------
# Testing
# ----------------------
q = QueueUsingList()

print(q.isempty())      # True
print(q.enqueue(10))
print(q.enqueue(20))
print(q.enqueue(30))
print(q.enqueue(40))
print(q.isempty())      # False
print("Dequeued:", q.deque())
print("Dequeued:", q.deque())
print("Size:", q.size())
print("Front:", q.front())

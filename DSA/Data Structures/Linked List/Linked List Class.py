class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at Head
    def insertAtHead(self, data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode

    # Insert at a given Index
    def insertAtIndex(self, data, index):
        if index < 0:
            print("❌ Invalid index")
            return

        newNode = Node(data)
        if index == 0:  # insert at head
            newNode.next = self.head
            self.head = newNode
            return

        temp = self.head
        count = 0
        while temp is not None and count < index - 1:
            temp = temp.next
            count += 1

        if temp is None:
            print("❌ Index out of bounds")
            return

        newNode.next = temp.next
        temp.next = newNode

    # Update node value at index
    def updateNode(self, valToUpdate, index):
        if index < 0:
            print("❌ Invalid index")
            return

        temp = self.head
        count = 0
        while temp is not None:
            if count == index:
                temp.data = valToUpdate
                return
            temp = temp.next
            count += 1

        print("❌ Index out of bounds")

    # Delete Head
    def DeleteAtHead(self):
        if self.head is None:
            print("❌ List is empty")
            return
        self.head = self.head.next

    # Delete at Index
    def DeleteAtIndex(self, index):
        if index < 0:
            print("❌ Invalid index")
            return
        if self.head is None:
            print("❌ List is empty")
            return

        if index == 0:
            self.head = self.head.next
            return

        temp = self.head
        count = 0
        while temp is not None and count < index - 1:
            temp = temp.next
            count += 1

        if temp is None or temp.next is None:
            print("❌ Index out of bounds")
            return

        temp.next = temp.next.next

    # Delete at Tail
    def DeleteAtTail(self):
        if self.head is None:
            print("❌ List is empty")
            return

        if self.head.next is None:  # only one element
            self.head = None
            return

        temp = self.head
        while temp.next.next is not None:
            temp = temp.next
        temp.next = None

    # Search by index
    def search(self, index):
        if index < 0:
            return None

        temp = self.head
        count = 0
        while temp is not None:
            if count == index:
                return temp.data
            temp = temp.next
            count += 1
        return None

    # Print LinkedList
    def print_LL(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    # Length of LinkedList
    def length_LL(self):
        count = 0
        temp = self.head
        while temp is not None:
            count += 1
            temp = temp.next
        return count


# ✅ Example Usage
ll = LinkedList()
ll.insertAtHead(10)
ll.insertAtHead(20)
ll.insertAtIndex(30, 1)
ll.insertAtIndex(40, 3)
ll.print_LL()  # 20 -> 30 -> 10 -> 40 -> None

print("Length:", ll.length_LL())  # 4
print("Search index 2:", ll.search(2))  # 10

ll.updateNode(99, 1)
ll.print_LL()  # 20 -> 99 -> 10 -> 40 -> None

ll.DeleteAtHead()
ll.print_LL()  # 99 -> 10 -> 40 -> None

ll.DeleteAtIndex(1)
ll.print_LL()  # 99 -> 40 -> None

ll.DeleteAtTail()
ll.print_LL()  # 99 -> None

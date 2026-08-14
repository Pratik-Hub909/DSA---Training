import sys

class Queue:

    def __init__(self, size):
        self.queueSize = size
        self.myQueue = []

    # Check if Queue is Full
    def isFull(self):
        if len(self.myQueue) == self.queueSize:
            return True
        else:
            return False

    # Check if Queue is Empty
    def isEmpty(self):
        if self.myQueue == []:
            return True
        else:
            return False

    # Enqueue: Insert Element
    def Enqueue(self, value):
        if self.isFull():
            print("Queue Full")
        else:
            self.myQueue.append(value)
            print("Value added!")

    # Dequeue: Remove Front Element
    def Dequeue(self):
        if self.isEmpty():
            print("Queue Empty")
        else:
            print(self.myQueue.pop(0))

    # Peek: Return Front Element
    def peek(self):
        if self.isEmpty():
            print("Empty Queue")
        else:
            print("Front Element:", self.myQueue[0])

    # Delete Queue
    def delete(self):
        if self.isEmpty():
            print("Empty Queue")
        else:
            self.myQueue = []
            print("Queue Deleted")

    # Display Queue
    def display(self):
        if self.isEmpty():
            print("Empty Queue")
        else:
            print(self.myQueue)


size = int(input("Enter Queue Size: "))
obj = Queue(size)

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. isFull")
    print("5. isEmpty")
    print("6. Display")
    print("7. Delete")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Insert Element: "))
        obj.Enqueue(value)

    elif choice == 2:
        obj.Dequeue()

    elif choice == 3:
        obj.peek()

    elif choice == 4:
        print(obj.isFull())

    elif choice == 5:
        print(obj.isEmpty())

    elif choice == 6:
        obj.display()

    elif choice == 7:
        obj.delete()

    elif choice == 8:
        sys.exit()

    else:
        print("Invalid Choice!!!")
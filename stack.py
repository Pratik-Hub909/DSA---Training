import sys

class Stack:

    # Constructor
    def __init__(self, stackSize):
        self.stackSize = stackSize
        self.myStack = []

    # isFull & isEmpty operation
    def isFull(self):
        if len(self.myStack) == self.stackSize:
            return True
        else:
            return False

    def isEmpty(self):
        if self.myStack == []:
            return True
        else:
            return False

    # Push: Insert Element
    def push(self, value):
        if self.isFull():
            print("Stack is Full (Overflow)")
        else:
            self.myStack.append(value)
            print("Elem. Pushed into Stack")

    # Pop: Removes top element
    def pop(self):
        if self.isEmpty():
            print("Stack is Empty (Underflow)")
        else:
            print(self.myStack.pop())

    # Peek: Return Top Element
    def peek(self):
        if self.isEmpty():
            print("No element in Stack")
        else:
            print("Top Element:", self.myStack[-1])

    # Delete
    def delete(self):
        self.myStack = []
        print("Stack Deleted")

    # Display the Stack
    def display(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(self.myStack)


size = int(input("Enter Stack Size: "))
obj = Stack(size)

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. isEmpty")
    print("5. isFull")
    print("6. Delete")
    print("7. Display")
    print("8. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        value = int(input("Enter Value to Push: "))
        obj.push(value)

    elif choice == 2:
        obj.pop()

    elif choice == 3:
        obj.peek()

    elif choice == 4:
        print(obj.isEmpty())

    elif choice == 5:
        print(obj.isFull())

    elif choice == 6:
        obj.delete()

    elif choice == 7:
        obj.display()

    elif choice == 8:
        sys.exit()

    else:
        print("Invalid Choice")
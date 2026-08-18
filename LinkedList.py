class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None #starting node
        self.tail = None #last node

    #add node in the end
    def insertEnd(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def displayLL(self):
        while self.head != None:
            print("|",self.head.data, "|", "--> ", end = "")
            self.head = self.head.next

    def searchNode(self, target):
        while self.head != None:
            if self.head.data == target:
                return True
            self.head = self.head.next
        return False

    def insertBeginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node


LL_obj = LinkedList()

LL_obj.insertEnd(10)
LL_obj.insertEnd(20)
LL_obj.insertEnd(30)
LL_obj.insertBeginning(5)
LL_obj.insertBeginning(2)
LL_obj.displayLL()

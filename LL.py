"""Linked list is a form  a sequential collection and it does not have to be in order.
A LL is made up of independent nodes that may contain any 
type of data and each node has ref. to the next node in the link"""

class Node:
	#constructor
	def __init__(self, data):
		#instance variable
		self.data =  data
		self.next = None
	#Node class responsible to creating independent node
class LinkedList:
	def __init__(self):
		self.head = None
		
Obj = LinkedList()

#Creating Nodes
Obj.head = Node(10)
second = Node(20)
third = Node(30)
fourth = Node(40)
fifth = Node(50)
sixth = Node(60)

#Connecting Nodes
Obj.head.next = second
second.next = third
third.next = fourth
fourth.next = fifth
fifth.next = sixth

#Printing Linkedlist
while Obj.head != None:
	print("|", Obj.head.data, "|", "->", end="")
	"""Node Address
	print("|", Obj.head.next, "|", "->", end="")"""
	Obj.head = Obj.head.next

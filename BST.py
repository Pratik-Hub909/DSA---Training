#In the left subtree the val of a node is less than or equal to its parent node's value
#In the right subree the val of of a node is greater than its parents node's value
#It performs faster than Binary Tree when inserting and deleting nodes

class BSTnode:
	def __init__(self, data):
		self.data = data 
		self.leftChild = None
		self.rightChild = None


def insertNode(rootNode, nodeValue):
	if rootNode.data is None:
		rootNode.data = nodeValue
		
	elif nodeValue <= rootNode.data:
		if rootNode.leftChild is None:
			rootNode.leftChild = BSTnode(nodeValue)
		else:
			insertNode(rootNode.leftChild, nodeValue)
			
	else:  # larger side
		if rootNode.rightChild is None:
			rootNode.rightChild = BSTnode(nodeValue)
		else:
			insertNode(rootNode.rightChild, nodeValue)


def preOrder(rootNode):
	if not rootNode:
		return
		
	print(rootNode.data, end=" ")
	preOrder(rootNode.leftChild)
	preOrder(rootNode.rightChild)


def inOrder(rootNode):
	if not rootNode:
		return
		
	inOrder(rootNode.leftChild)
	print(rootNode.data, end=" ")
	inOrder(rootNode.rightChild)


def postOrder(rootNode):
	if not rootNode:
		return
		
	postOrder(rootNode.leftChild)
	postOrder(rootNode.rightChild)
	print(rootNode.data, end=" ")


def SearchNode(rootNode, value):
	if rootNode is None:
		return False
	if rootNode.data == value:
		return True
		
	elif value < rootNode.data:
		return SearchNode(rootNode.leftChild, value)
		
	else:
		return SearchNode(rootNode.rightChild, value)
		

newBST = BSTnode(None)

insertNode(newBST, 70)
insertNode(newBST, 50)
insertNode(newBST, 90)
insertNode(newBST, 30)
insertNode(newBST, 60)
insertNode(newBST, 80)
insertNode(newBST, 100)
insertNode(newBST, 20)
insertNode(newBST, 40)

print("Preorder:")
preOrder(newBST)
print()

print("Inorder:")
inOrder(newBST)
print()

print("Postorder:")
postOrder(newBST)
print()

print(SearchNode(newBST, 60))

"""
Preorder = 70 50 30 20 40 60 90 80 100
Inorder = 20 30 40 50 60 70 80 90 100
Postorder = 20 40 30 60 50 80 100 90 70
"""

class Tree:
	def __init__(self, data):
		self.data = data # [N1] [N2] [N3] [N4] [N5] ----- [N10]
		self.children = []
		
	def addChild(self, node):
		self.children.append(node)
		
	def __str__(self, level =0):
		ret = " "* level + str(self.data) + "\n"
		for child in self.children:
			ret += child.__str__(level + 1)
		return ret 

rootNode = Tree('N1')
n2 = Tree('N2')
n3 = Tree('N3')
rootNode.addChild(n2)
rootNode.addChild(n3)

#N2 Branch

n4 = Tree('N4')
n5 = Tree('N5')
n2.addChild(n4)
n2.addChild(n5)

#N3 Branch

n9 = Tree('N9')
n10 = Tree('N10')
n4.addChild(n9)
n4.addChild(n10)

n6 = Tree('N6')
n7 = Tree('N7')
n3.addChild(n6)
n3.addChild(n7)

print(rootNode)

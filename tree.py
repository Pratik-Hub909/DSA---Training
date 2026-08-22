"""
A tree is non-linear DS with hierarchical relationships btw. 
its elements without having any cycle, it is basically reversed from a real life tree.
Examples: File system on a computer. Google Drive. Github repos.
Adv:
-Quicker & Easier data access
-Stores hir. data, like fold structure, organization structure, XML/HTML data 
-Diff types of DS: BST, AVL, Red Black Tree, Trie
"""

class Tree:
	def __init__(self, data):
		self.data = data # [Drink] [Hot] [Cold] ['Tea'] ['Cofee']
		self.children = []
		
	def addChild(self, node):
		self.children.append(node)
		
	def __str__(self, level =0):
		ret = " "* level + str(self.data) + "\n"
		for child in self.children:
			ret += child.__str__(level + 1)
		return ret 
	
	
rootNode = Tree('Drinks')
hot = Tree('Hot')
cold = Tree('Cold')
rootNode.addChild(hot)
rootNode.addChild(cold)

tea = Tree('Tea')
cofee = Tree('Cofee')
hot.addChild(tea)
hot.addChild(cofee)

non_alc = Tree('Non Alcoholic')
alc = Tree('Alcoholc')
cold.addChild(non_alc)
cold.addChild(alc)

print(rootNode)

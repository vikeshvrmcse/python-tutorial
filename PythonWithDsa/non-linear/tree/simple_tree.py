class Node:
    def __init__(self, data):
        self.left=None
        self.right=None
        self.up=None
        self.down=None
        self.data=data

class Tree:
    def __init__(self, data):
        self.node=Node(data)

    def insertLeftNode(self, data, node=None):
        if node is None:
            node=self.node
        if node.left is None:
            node.left=Node(data)
        else:
            self.insertLeftNode(data, node.left)

    def insertRightNode(self, data, node=None):
        if node is None:
            node=self.node
        if node.right is None:
            node.right=Node(data)
        else:
            self.insertRightNode(data, node.right)
    def insertUpNode(self, data, node=None):
        if node is None:
            node=self.node
        if node.up is None:
            node.up=Node(data)
        else:
            self.insertUpNode(data, node.up)
    def insertDownNode(self, data, node=None):
        if node is None:
            node=self.node
        if node.down is None:
            node.down=Node(data)
        else:
            self.insertDownNode(data, node.down)
    def traverseTree(self, node=None):
        if node is None:
            node=self.node
        if node.left:
            self.traverseTree(node.left)
        if node.up:
            self.traverseTree(node.up)
        if node.down:
            self.traverseTree(node.down)
        print(node.data)
        if node.right:
            self.traverseTree(node.right)

# node1=Node(10)
# node1.left=Node(12)
# node1.left.left=Node(13)
# node1.right=Node(20)
# node1.right.right=Node(45)
tree = Tree(11)
tree.insertLeftNode(8)
tree.insertLeftNode(7)
tree.insertLeftNode(6)
tree.insertLeftNode(5)
tree.insertRightNode(11)
tree.insertRightNode(12)
tree.insertRightNode(13)
tree.insertRightNode(14)
tree.insertUpNode(15)
tree.insertUpNode(16)
tree.insertUpNode(18)
tree.insertUpNode(19)
tree.traverseTree()

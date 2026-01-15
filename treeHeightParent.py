class node:
    def __init__(self, v, h, p):
        self.value = v
        self.height = h
        self.parent = p
        self.left = None
        self.right = None
        # self.bf = self.left.height - self.right.height

class tree:
    def __init__(self, root):
        self.root = root
    def buildTree(self, height, parent): # build a perfect binary tree
        if height <= 0:
            return None
        c = 1
        def build(height, parent):
            nonlocal c
            if height <= 0:
                return None
            n = node(v = c, h = height, p = parent)
            n.left = node(height - 1, n)
            n.right = node(height - 1, n)
            return n
    def height(self, node): # calculate the node's height without referring o node.height
        if not node:
            return 0
        h = 1 + max(height(node.left) + height(node.right))
        return h
    def preorder(self, node): 
        if not node:
            return
        print(f"preorder node: {node.value}")
        self.preorder(node.left)
        self.preorder(node.right)
        return
    def inorder(self, node):
        if not node:
            return
        inorder(node.left)
        print(f"inorder node: {node.value}")
        inorder(node.right)
    def postorder(self, node):
        if not node:
            return
        postorder(node.left)
        postorder(node.right)
        print(f"postorder node: {node.value}")
        return
    from collections import deque  
    def levelorder(self, node):
        q = deque()
        q.appendleft(node)
        while q:
            n = q.pop()
            print(f"levelorder node: {n.value}")
            if n.left:
                q.appendleft(n.left)
            if n.right:
                q.appendleft(n.right)
        return
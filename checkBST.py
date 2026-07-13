import sys


class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.data:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def isBST(node, minKey, maxKey):
    if node is None:
        return True
    if node.data < minKey or node.data > maxKey:
        return False
    return isBST(node.left, minKey, node.data) and isBST(node.right, node.data, maxKey)


def checkforBST(root):
    if isBST(root, -sys.maxsize, sys.maxsize):
        print("BST")
    else:
        print("Not a BST")


if __name__ == '__main__':
    keys = [15, 10, 20, 8, 12, 16, 25]
    root = None
    for key in keys:
        root = insert(root, key)
    checkforBST(root)

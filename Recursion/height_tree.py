class Node:
    def __init__(self,value):
        self.data=value
        self.left=None
        self.right=None


def height_tree(root:Node):
    if root is None:
        return -1
    l_height=height_tree(root.left)
    r_height=height_tree(root.right)
    return max(l_height,r_height)+1

if __name__ == "__main__":
    root=Node(12)
    root.left=Node(8)
    root.right = Node(18)
    root.left.left = Node(5)
    root.left.right = Node(11)
    print(height_tree(root))

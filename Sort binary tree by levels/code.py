class Node:
    def __init__(self, L, R, n):
        self.left = L
        self.right = R
        self.value = n

def tree_by_levels(node):
    if node is None:
        return []
    nodes = [node]
    output = [node.value]
    while nodes:
        if isinstance(nodes[0].left, Node):
            nodes.append(nodes[0].left)
            output.append(nodes[0].left.value)
        if isinstance(nodes[0].right, Node):
            nodes.append(nodes[0].right)
            output.append(nodes[0].right.value)
        nodes.pop(0)
    return output

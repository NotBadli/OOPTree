# Pre-order traversal
def pre_order(node):
    if node is None:
        return []
    output = []
    def rec_pre_order(node, output: list):
        output.append(node.data)
        if node.left is not None:
            output = rec_pre_order(node.left, output)
        if node.right is not None:
            output = rec_pre_order(node.right, output)
        return output
    return rec_pre_order(node, output)

# In-order traversal
def in_order(node):
    if node is None:
        return []
    output = []
    def rec_in_order(node, output: list):
        if node.left is not None:
            output = rec_in_order(node.left, output)
        output.append(node.data)
        if node.right is not None:
            output = rec_in_order(node.right, output)
        return output
    return rec_in_order(node, output)

# Post-order traversal
def post_order(node):
    if node is None:
        return []
    output = []
    def rec_pre_order(node, output: list):
        if node.left is not None:
            output = rec_pre_order(node.left, output)
        if node.right is not None:
            output = rec_pre_order(node.right, output)
        output.append(node.data)
        return output
    return rec_pre_order(node, output)

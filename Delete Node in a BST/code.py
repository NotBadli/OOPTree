# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None
        if root.val == key:
            if not root.left:
                root = root.right
            elif not root.right:
                root = root.left
            else:
                successor = root.right
                while successor.left:
                    successor = successor.left
                root.val = successor.val
                root.right = self.deleteNode(root.right, successor.val)
        else:
            if root.left is not None:
                root.left = self.deleteNode(root.left, key)
            if root.right is not None:
                root.right = self.deleteNode(root.right, key)
        return root

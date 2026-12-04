#104 Maximum Depth of Binary Tree
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def maxDepth(self, root):
    """
    :type root: Optional[TreeNode]
    :rtype: int
    """
    if not root:
        return 0
    left_dpt = self.maxDepth(root.left)
    right_dpt = self.maxDepth(root.right)
    return 1 + max(left_dpt, right_dpt)
print(maxDepth([3,9,20,None,None,15,7]))

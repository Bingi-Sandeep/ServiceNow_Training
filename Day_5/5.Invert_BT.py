#226 Invert Binary Tree
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
def invertTree(root):
    if not root:
        return root
    invertTree(root.left)
    invertTree(root.right)
    root.left, root.right = root.right, root.left
    return root
print(invertTree([4,2,7,1,3,6,9]))

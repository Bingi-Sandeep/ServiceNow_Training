#98 Validate BST
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def isValidBST(self, root):
    """
    :type root: Optional[TreeNode]
    :rtype: bool
    """
    res = []
    def solve(node):
        if node == None:
            return 
        solve(node.left)
        res.append(node.val)
        solve(node.right)
    solve(root)
    for i in range(len(res) - 1):
        if res[i] >= res[i + 1]:
            return False
    return True

print(isValidBST([2,1,3]))


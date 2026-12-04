#94 Binary Tree Inorder Traversal
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def inorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        res = []
        def solve(node):
            if node == None:
                return 
            solve(node.left)
            res.append(node.val)
            solve(node.right)
        solve(root)
        return res
    print(inorderTraversal([1,None,2,3]))
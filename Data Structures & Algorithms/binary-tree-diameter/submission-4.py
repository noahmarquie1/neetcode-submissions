# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # The longest path containing any root is the depth of 
        #  the right subtree plus the depth of the left subtree,
        #  so find the max of the max paths containing every node
        #  as root
        self.res = 0

        def dfs(root: Optional[TreeNode]):
            if root == None:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)
            self.res = max(self.res, left + right)
            return 1 + max(left, right)

        dfs(root)
        return self.res


        
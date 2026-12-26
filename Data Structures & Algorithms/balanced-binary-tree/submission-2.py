# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # We should do a recursive DFS through the tree
        #  at each node, check that the heights of subtrees
        #  differ by at most one, if we can get to the end of
        #  the tree without breaking this, the tree is balanced
        self.balanced = True

        def dfs(root: Optional[TreeNode]):
            # first find height of subtrees recursively, 
            #  then compare them
            if root == None:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)
            if abs(left - right) > 1:
                self.balanced = False
                return 0
            return 1 + max(left, right)

        dfs(root)
        return self.balanced
        
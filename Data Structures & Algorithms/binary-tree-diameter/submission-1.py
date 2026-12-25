# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.max_diameter = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # The longest path containing any root is the depth of 
        #  the right subtree plus the depth of the left subtree,
        #  so find the max of the max paths containing every node
        #  as root
        if root == None:
            return 0

        def traverse_height(root: Optional[TreeNode]):
            if root == None:
                return 0

            l_height = traverse_height(root.left)
            r_height = traverse_height(root.right)
            self.max_diameter = max(
                self.max_diameter, 
                l_height + r_height
            )
            return 1 + max(l_height, r_height)

        traverse_height(root)
        return self.max_diameter


        
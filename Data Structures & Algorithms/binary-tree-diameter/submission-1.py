# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_diameter = 0

        def height(node):
            if not node:
                return 0
            h_l, h_r = height(node.left), height(node.right)
            if h_l + h_r > self.max_diameter:
                self.max_diameter = h_l + h_r
            return max(h_l, h_r) + 1

        height(root)
        return self.max_diameter
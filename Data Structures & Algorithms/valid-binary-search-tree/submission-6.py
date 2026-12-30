# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # self.is_valid = True
        # left, right = float("-inf"), float("inf")

        def dfs(node, left, right):
            if not node:
                return True
            if not (left < node.val < right):
                return False
            return dfs(node.right, node.val, right) and dfs(node.left, left, node.val)
            # if node.left:
            #     if node.left.val < node.val:
            #         self.max = node.val
            #     else:
            #         self.is_valid = False
            # if node.right:
            #     if node.right.val > node.val:
            #         self.min = node.val
            #     else: self.is_valid = False

            
        return dfs(root, float("-inf"), float("inf"))
        
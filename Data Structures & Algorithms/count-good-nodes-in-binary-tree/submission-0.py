# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0

        def dfs(node, lower_limit):
            if not node:
                return
            print(node.val)
            if node.val >= lower_limit:
                self.count += 1
            lower_limit = max(node.val, lower_limit)
            dfs(node.left, lower_limit)
            dfs(node.right, lower_limit)
        
        dfs(root, float("-inf"))
        return self.count
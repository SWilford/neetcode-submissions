# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(root, maxVal):
            if not root:
                return 0
            
            counter = None
            if root.val >= maxVal:
                counter = 1
            else:
                counter = 0

            maxVal = max(maxVal, root.val)
            counter += dfs(root.left, maxVal)
            counter += dfs(root.right, maxVal)
            return counter
        
        return dfs(root, root.val)
            
            
            
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        preOrderIndex = 0
        inOrderIndex = 0

        def dfs(maxValue):
            nonlocal preOrderIndex, inOrderIndex

            if preOrderIndex >= len(preorder):
                return None
            if inorder[inOrderIndex] == maxValue:
                return None

            root = TreeNode(preorder[preOrderIndex])
            preOrderIndex += 1
            root.left = dfs(root.val)
            inOrderIndex += 1
            root.right = dfs(maxValue)

            return root

        return dfs(float('inf'))


            



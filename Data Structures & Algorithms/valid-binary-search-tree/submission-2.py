# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def isValidNode(root, leftBound, rightBound):
            if not root:
                return True

            if not (leftBound < root.val < rightBound):
                return False

            leftValid = isValidNode(root.left, leftBound, root.val)
            rightValid = isValidNode(root.right, root.val, rightBound)
            return leftValid and rightValid

        return isValidNode(root, float('-inf'), float('inf'))
            
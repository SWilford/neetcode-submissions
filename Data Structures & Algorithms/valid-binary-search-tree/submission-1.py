# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def valid(root, leftBound, rightBound):
            if not root:
                return True

            if not (leftBound < root.val < rightBound):
                return False

            leftSide = valid(root.left, leftBound, root.val)
            rightSide = valid(root.right, root.val, rightBound)
            return leftSide and rightSide

        return valid(root, float("-inf"), float("inf"))
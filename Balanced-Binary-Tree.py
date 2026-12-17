# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #function which will caluclate the different /height
        #we pass both the root.left and root.right 
        # and chekc if it passes the condition of height <1 
        self.flag=True
        self.helper(root)
        return self.flag

    def helper(self,root):
        if root is None:
            return 0
        left=0
        right=0
        if self.flag:
            left=self.helper(root.left)+1
        if self.flag:
            right=self.helper(root.right)+1
        if abs(left-right)>1:
            self.flag=False
        return max(left,right)
        
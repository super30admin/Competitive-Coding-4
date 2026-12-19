# Time Complexity : O(n)
# Space Complexity : O(h)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Given function returns a boolean value, to check the heigh of subtrees define a height function.
#          2. Each recursive call on a node returns its own height i.e., 1 + max of its left and right subtree.
#          3. Fail fast if height difference is more than 1 and return -1 to the caller.


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def _height(node):
            if not node:
                return 0
            
            lh = _height(node.left)
            if lh == -1:
                return -1

            rh = _height(node.right)
            if rh == -1:
                return -1

            if abs(lh - rh) > 1:
                return -1
            
            return 1 + max(lh, rh)
        
        return _height(root) != -1
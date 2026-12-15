# I have only implemented the class Solution.
# Input: root = [3,9,20,null,null,15,7]

# TC: O(n)
# SC: O(n)

# from collections import deque
# from typing import List, Optional

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [True, 0]

            left, right = dfs(root.left), dfs(root.right)
            balanced = left[0] and right[0] and abs(left[1]-right[1]) <= 1
            return [balanced, 1 + max(left[1], right[1])]

        return dfs(root)[0]


# def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
#     if not values or values[0] is None:
#         return None

#     root = TreeNode(values[0])
#     queue = deque([root])
#     i = 1

#     while queue and i < len(values):
#         node = queue.popleft()

#         if i < len(values) and values[i] is not None:
#             node.left = TreeNode(values[i])
#             queue.append(node.left)
#         i += 1

#         if i < len(values) and values[i] is not None:
#             node.right = TreeNode(values[i])
#             queue.append(node.right)
#         i += 1

#     return root


# root = build_tree([3, 9, 20, None, None, 15, 7])
# sol = Solution()
# print(sol.isBalanced(root))
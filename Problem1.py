# I have only implemented the class Solution.

# Input: head = [1,2,2,1]

# TC: O(n)
# SC: O(1)

# from typing import Optional
# from typing import List



# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next



class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp

        left, right = head, prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True





# def build_linked_list(values: list[int]) -> Optional[ListNode]:
#     dummy = ListNode(0)
#     curr = dummy
#     for v in values:
#         curr.next = ListNode(v)
#         curr = curr.next
#     return dummy.next

# head = build_linked_list([1, 2, 2, 1])
# sol = Solution()
# print(sol.isPalindrome(head))
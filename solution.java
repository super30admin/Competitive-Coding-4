/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode(int x) {
 *         val = x;
 *         next = null;
 *     }
 * }
 */

//160. Intersection of Two Linked Lists
// Approach:
// 1. Count the lengths of both linked lists.
// 2. Advance the pointer of the longer list by the difference in lengths.
// 3. Move both pointers together until they meet; return the intersection node or null.
//
// Time Complexity: O(m + n)
// Space Complexity: O(1)
// Did this code successfully run on LeetCode: Yes
// Any problem you faced while coding: No

public class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {

        int lenA = 0;

        ListNode curr = headA;

        while(curr != null) {
            lenA++;
            curr = curr.next;
        }
        
        int lenB = 0;

        curr = headB;
        
        while(curr != null) {
            lenB++;
            curr = curr.next;
        }

        while(lenA > lenB){
            headA = headA.next;
            lenA--;
        }

        while(lenA < lenB){
            headB = headB.next;
            lenB--;
        }

        while(headA != headB){
            headA = headA.next;
            headB = headB.next;
        }
        return headA;
    }
}

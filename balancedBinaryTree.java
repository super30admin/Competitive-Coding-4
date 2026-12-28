// Time Complexity : O(N)
// Space Complexity : O(H)
// Did this code successfully run on Leetcode : yes
// Any problem you faced while coding this :

// Approach: Use bottom-up DFS to calculate the height of the left and right subtrees,
// returning -1 if either subtree is unbalanced or their height difference is greater than 1.

/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public boolean isBalanced(TreeNode root) {
        int result = helper(root);
        if(result == -1){
            return false;
        }else{
            return true;
        }
    }
    private int helper(TreeNode root){
        if(root == null){
            return 0;
        }
        int left = helper(root.left);
        if(left == -1){
            return -1;
        }
        int right = helper(root.right);
        if(right == -1 || Math.abs((left - right)) > 1){
            return -1;
        }
        return 1 + Math.max(left, right);
    }
}
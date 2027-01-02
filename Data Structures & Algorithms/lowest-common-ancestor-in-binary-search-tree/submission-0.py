# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        
        if p.val > root.val and q.val > root.val:
            return  self.lowestCommonAncestor(root.right, p, q)
        
        return root

# Solution
# Main hint is that it's binary search tree, so it's kinda sorted. If both p and q are lower than our root then we need to search more to the left, otherwise to the right. Any other case is our main ancestor and we return it

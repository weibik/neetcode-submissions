# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def is_same(a: TreeNode | None, b: TreeNode | None) -> bool:

            if not a and not b:
                return True
            if not a or not b:
                return False
            if a.val != b.val:
                return False

            return (is_same(a.left, b.left) and 
            is_same(a.right, b.right))

        if not root:
            return False

        if is_same(root, subRoot):
            return True
        
        return ((self.isSubtree(root.left, subRoot) or (self.isSubtree(root.right, subRoot))))

# Solution
# Recursively go through the whole tree and return false if nodes do not match. When we met none then it means there was a match. After that we simply run this function via both left and right sides of the three and if any of them matches we are good

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
            depth = 0

            return self.depth(depth, root)

    def depth(self, depth, root):
        if root is None:
            return depth
        max_depth = depth + 1
        return max(self.depth(max_depth, root.right), self.depth(max_depth, root.left))

# Solution
# Easy problem - just go through the binary tree and increase the counter by one until end of the tree is met
        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
            root = self.reverseTree(root)
            return root

    def reverseTree(self, root):
        if root is None:
            return 

        root.left, root.right = root.right, root.left
        self.reverseTree(root.left)
        self.reverseTree(root.right)
        return root

    # Solution
    # Basic problem of binary search to practice; essentially just do recurisve functions that go deeper into the three and swaps the leafs each time 
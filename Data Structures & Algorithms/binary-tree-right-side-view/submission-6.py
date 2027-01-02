# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        q = collections.deque([root])

        while q:
            most_right = None

            for i in range(len(q)):
                node = q.popleft()
                if node:
                    most_right = node
                    q.append(node.left)
                    q.append(node.right)
            if most_right:
                res.append(most_right.val)

        return res

# Solution
# BFS: process the tree one level at a time, from left to right.
# Each node overwrites most_right. After the last node of the level,
# most_right is the node that is visible from the right side.
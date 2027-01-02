# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        q = collections.deque()
        q.append(root)

        while q:
            q_len = len(q)
            level = []

            for i in range(q_len):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                res.append(level)

        return res


# Solution
# BFS (Breadth-First Search) alghoritm - it's a method to visit all nodes in a tree at one level and continuing into the next level.
# BFS uses a queue and goes level by level.
# DFS uses recursion or a stack and goes deep first.
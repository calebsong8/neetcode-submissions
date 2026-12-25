# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = deque()
        q.append(root)

        while q:
            level = len(q)
            vals = []
            for _ in range(level):
                node = q.popleft()
                if node:
                    vals.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if len(vals) != 0:
                res.append(vals)

        return res


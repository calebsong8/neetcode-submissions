# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        '''
        have to know the depth of each value
        bfs would lowk be rlly easy for this
        find maxDepth first
        '''
        if not root:
            return []
        depth = self.maxDepth(root)
        res = [[] for _ in range(depth)]
        qu = deque([(root, 0)])
        while qu:
            node, level = qu.popleft()
            res[level].append(node.val)
            if node.left:
                qu.append((node.left, level+1))
            if node.right:
                qu.append((node.right, level+1))
        return res

    def maxDepth(self, root):
        if not root:
            return 0
        return max(1+self.maxDepth(root.left), 1+self.maxDepth(root.right))

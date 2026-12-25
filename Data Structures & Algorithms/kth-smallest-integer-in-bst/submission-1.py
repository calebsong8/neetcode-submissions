# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        '''
        traversal order i think?
        1st smallest will be left most, then the root, then the right, then
        the root of that root, so on so on...
        make an array and add the vals to the array in order, then take the k-1
        index of the array
        '''
        nodes = []
        def dfs(root):
            if not root:
                return None
            dfs(root.left)
            nodes.append(root.val)
            dfs(root.right)
        dfs(root)
        return nodes[k-1]

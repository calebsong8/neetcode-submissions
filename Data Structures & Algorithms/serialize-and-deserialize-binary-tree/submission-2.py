# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        '''
        Order from left to right in each level

        BFS traversal

        Encode with length of num, then #, then the number

        null children can be counted as None and treated in deserialization
        '''
        ret = []
        q = deque()
        q.append(root)

        while q:
            node = q.popleft()
            if not node:
                ret.append('4')
                ret.append('#')
                ret.append("None")
            else:
                q.append(node.left)
                q.append(node.right)
                nodeVal = node.val
                ret.append(str(len(str((nodeVal)))))
                ret.append('#')
                ret.append(str(nodeVal))
        
        return "".join(ret)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        '''
        Convert string to array of values
        The children of each node of n index are 2n+1 and 2n+2
        '''
        vals = []
        l = r = 0
        while r < len(data) - 1:
            while data[r] != '#':
                r += 1
            length = int(data[l:r])
            l = r+1+length
            if data[r+1:l] == "None":
                vals.append(None)
            else:
                vals.append(int(data[r+1:l]))
            r = l
        
        print(vals)
        q = deque()
        if vals[0] == None:
            return None
        root = TreeNode(vals[0])
        q.append(root)
        idx = 1
        while q:
            node = q.popleft()
            if vals[idx] != None:
                node.left = TreeNode(vals[idx])
                q.append(node.left)
            idx += 1
            if vals[idx] != None:
                node.right = TreeNode(vals[idx])
                q.append(node.right)
            idx += 1

        return root
            

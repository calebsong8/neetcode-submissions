class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
    
class Trie:
    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.isEnd = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = Trie()
        ROWS, COLS = len(board), len(board[0])
        res, visited = set(), set()

        for word in words:
            root.addWord(word)

        def dfs(word, r, c, node):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in visited or board[r][c] not in node.children:
                return
            visited.add((r, c))
            word += board[r][c]
            node = node.children[board[r][c]]
            if node.isEnd == True:
                res.add(word)
            dfs(word, r, c+1, node)
            dfs(word, r, c-1, node)
            dfs(word, r+1, c, node)
            dfs(word, r-1, c, node)
            visited.remove((r, c))
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs("", r, c, root.root)
        
        return list(res)

        
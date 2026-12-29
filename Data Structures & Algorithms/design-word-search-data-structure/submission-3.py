class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False
    
class WordDictionary:
    '''
    How to implement dots for the skip structure
    Diff from normal tries in that a dot symbolizes if the rest of the string is in
    ANY of the children its valid

    one solution: when a '.' comes up, iterate through every child and return true 
    if one of them returns True
    '''
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            i = ord(c)  - ord('a')
            if curr.children[i] == None:
                curr.children[i] = TrieNode()
            curr = curr.children[i]
        curr.isEnd = True

    def search(self, word: str) -> bool:
        def dfs(node, idx):
            if idx == len(word):
                return node.isEnd
            curr = node
            for i in range(idx, len(word)):
                if word[i] == '.':
                    for child in curr.children:
                        if child != None:
                            if dfs(child, i+1):
                                return True
                    return False
                else:
                    j = ord(word[i]) - ord('a')
                    if curr.children[j] == None:
                        return False
                    curr = curr.children[j]
            return curr.isEnd
                    
        return dfs(self.root, 0)
        
        
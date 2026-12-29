class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        ''' 
        lexicographic sorting: a before b, b before c, c before d
        aka: a -> b -> c ..., directed graph
        Case 1: Bypass: cycle in the directed graph
        Case 2: a str is a prefix of the previous string

        Can create a mapping of a character to its lexicographic greater character
        Each new mapping can be created in the first instance 
        when a word and its prev word differ in a character
            While we do this check if a word is a prefix of its prev word

        After we create the mapping, we can construct the word by running through
        its mapping from the first character of the first word, keeping a set of
        visited character, and returning false if we detected a cycle

        ab ca cb ce
        a < c
        a < b < c
        acb c -> nope!

        abc (c is not on the path of b)
        acb

        abcd (c is on the path of b)
        case 1: characters don't interact
            doesn't matter the order you add them into the string
            add them both in
        case 2: character DO interact
            one dfs path will eventually reach the other character, so you
            have to be careful about which one to add in first
        
        solution: take the max of the curr string forming and the res string, and
        return the max string formed

        a is neighbors with b and d
        '''

        wordMap = {c : [] for word in words for c in word}
        for i in range(1, len(words)):
            curr = words[i]
            prev = words[i-1]
            minLen = min(len(curr), len(prev))
            if len(curr) < len(prev) and curr == prev[:len(curr)]:
                return ""
            for j in range(minLen):
                if curr[j] != prev[j]:
                    wordMap[prev[j]].append(curr[j])
                    break
        
        visited = {}
        res = []
        def dfs(c):
            if c in visited:
                return visited[c]
            visited[c] = True
            for nbr in wordMap[c]:
                if dfs(nbr):
                    return True
            visited[c] = False
            res.append(c)
        
        for c in wordMap:
            if dfs(c):
                return ""
        
        res.reverse()
        return "".join(res)
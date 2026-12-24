class Solution:
    def isValid(self, s: str) -> bool:
        '''
        stack
        map closed to open
        if curr val on stack maps to prev val pop
        else add
        '''
        closeToOpen = {')' : '(', '}' : '{', ']' : '['}
        stack = []

        for c in s:
            if not stack:
                stack.append(c)
            else:
                if c in closeToOpen and stack[len(stack)-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    stack.append(c)
        
        return not stack

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i in '{[(':
                stack.append(i)
            elif i in '}])':
                if not stack:
                    return False
                val = stack.pop()
                if val == '{' and i != '}':
                    return False
                elif val == '(' and i != ')':
                    return False
                elif val == '[' and i != ']':
                    return False
        
        return not stack

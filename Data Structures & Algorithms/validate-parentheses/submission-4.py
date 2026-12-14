class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        op = {'(', '{', '['}
        close = {')', '}', ']'}

        for c in s:

            if c in op:
                stack.append(c)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if c == ')' and top != '(':
                    return False
                if c == ']' and top != '[':
                    return False 
                if c == '}' and top != '{':
                    return False 
        
        return not stack
            

        
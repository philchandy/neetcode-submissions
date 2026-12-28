class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close = {'(':')','{':'}','[':']'}
        for char in s:
            if char in close.values():
                t = stack.pop() if stack else None
                if close.get(t) != char:
                    return False
            else: 
                stack.append(char)
        return True if not stack else False
                
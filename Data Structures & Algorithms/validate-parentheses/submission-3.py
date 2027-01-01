class Solution:
    def isValid(self, s: str) -> bool:
        parentheses_map = {"]": "[", "}": "{", ")": "("}
        stack = []
        for c in s:
            if c in parentheses_map:
                if stack and parentheses_map[c] == stack[-1]:
                    stack.pop()
                else: return False
            else:
                stack.append(c)
        
        return True if not stack else False
            

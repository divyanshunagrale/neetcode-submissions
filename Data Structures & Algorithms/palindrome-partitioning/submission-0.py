class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        res = list()
        part = list()

        def dfs(start):
            if start >= n:
                res.append(part.copy())
                return
            for end in range(start, n):
                substring = s[start:end+1]
                if self.is_palindrome(substring):
                    part.append(substring)
                    dfs(end+1)
                    part.pop()

        dfs(0)
        return res
    
    def is_palindrome(self, s: str) -> bool:
        if s == s[::-1]:
            return True
        return False
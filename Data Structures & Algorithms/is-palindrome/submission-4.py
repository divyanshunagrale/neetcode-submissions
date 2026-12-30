class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s)-1
        while l < r:
            while (not s[l].isalnum()) and l < r:
                l += 1
            while (not s[r].isalnum()) and l < r:
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True





        # o(n) space -- bad
        # s = ''.join(c.lower() if c.isalnum() else '' for c in s)
        # print(s)
        # if s == '' or len(s) == 1:
        #     return True
        # l, r = 0, len(s)-1
        # while r >= l:
        #     if s[l] != s[r]:
        #         return False
        #     l += 1
        #     r -= 1
        # return True
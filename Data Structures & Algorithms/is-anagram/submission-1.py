class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def get_hash(string):
            freq = dict()
            for c in string:
                if c not in freq:
                    freq[c] = 1
                else:
                    freq[c] += 1
            return freq
        
        if len(s) != len(t):
            return False
        hash_s, hash_t = get_hash(s), get_hash(t)
        for c in hash_s:
            if c not in hash_t:
                return False
            elif hash_s[c] != hash_t[c]:
                return False
        
        return True


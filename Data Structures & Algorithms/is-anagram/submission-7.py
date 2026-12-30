class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        def counter(string: str) -> dict[str,int]:
            freq = defaultdict(int)
            for c in string:
                freq[c] += 1
            return freq

        s_counter = counter(s)
        t_counter = counter(t)
        return True if s_counter == t_counter else False
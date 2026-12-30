class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            atoi_map = [0] * 26
            for c in s:
                idx = ord(c) - ord('a')
                atoi_map[idx] += 1
            groups[tuple(atoi_map)].append(s)

        res = []
        for v in groups.values():
            res.append(v)
        return res
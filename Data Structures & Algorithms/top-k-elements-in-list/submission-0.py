class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_hash = dict()
        n = len(nums)
        
        for num in nums:
            if num not in count_hash:
                count_hash[num] = 0
            count_hash[num] += 1

        count_list = [[] for _ in range(n)]
        for num, count in count_hash.items():
            count_list[count-1].append(num)

        res = []
        while n >= 0:
            n -= 1
            if count_list[n]:
                for num in count_list[n]:
                    res.append(num)
                    if len(res) == k:
                        return res
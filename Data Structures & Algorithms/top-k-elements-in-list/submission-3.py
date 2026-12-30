class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_hash = Counter(nums)
        n = len(nums)

        count_list = [[] for _ in range(n+1)]
        for num, count in count_hash.items():
            count_list[count].append(num)

        res = []
        for i in range(n, 0, -1):
        # while n >= 0:
        #     n -= 1
            for num in count_list[i]:
                res.append(num)
                if len(res) == k:
                    return res
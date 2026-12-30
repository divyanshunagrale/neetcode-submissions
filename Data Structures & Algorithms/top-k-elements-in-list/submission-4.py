class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        count_list = [[] for _ in range(n+1)]
        count = Counter(nums)
        for num, count in count.items():
            count_list[count].append(num)

        res = []
        for i in range(n, -1, -1):
            for num in count_list[i]:
                res.append(num)
                if len(res) == k:
                    return res
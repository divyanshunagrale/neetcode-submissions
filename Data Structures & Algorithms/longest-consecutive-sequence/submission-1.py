class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        nums = set(nums)
        for num in nums:
            if (num - 1) not in nums:
                x = num + 1
                while x in nums:
                    x += 1
                res = max(res, x - num)

        return res
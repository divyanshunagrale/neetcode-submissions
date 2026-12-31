class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        res = 1
        nums = set(nums)
        for num in nums:
            if (num - 1) not in nums:
                seq_len = 1
                x = num + 1
                while x in nums:
                    seq_len += 1
                    x += 1
                res = max(res, seq_len)

        return res
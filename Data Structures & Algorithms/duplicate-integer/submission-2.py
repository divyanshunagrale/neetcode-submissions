class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        hash_set = set(nums)
        if n == len(hash_set):
            return False
        return True
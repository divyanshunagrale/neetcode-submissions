class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Use while loop to solve this next time


        n = len(nums)
        if n == 1 and nums[0] != target:
            return -1
        mid = (n // 2)
        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            return self.search(nums[:mid], target)
        else:
            temp = self.search(nums[mid:], target)
            if temp == -1:
                return -1
            else:
                return mid + temp
        

        
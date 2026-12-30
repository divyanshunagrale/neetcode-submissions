class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left_idx = 0
        right_idx = len(numbers)-1
        while numbers[right_idx] + numbers[left_idx] != target:
            sum = numbers[right_idx] + numbers[left_idx]
            if sum < target:
                left_idx += 1
            else:
                right_idx -= 1
        return [left_idx+1, right_idx+1]

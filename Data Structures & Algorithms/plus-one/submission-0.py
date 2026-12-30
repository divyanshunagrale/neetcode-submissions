class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 0

        for i, digit in zip(range(len(digits) - 1, -1, -1), reversed(digits)):
            print(i, digit)
            if i == len(digits) - 1 or carry == 1:
                digit += 1
                if digit == 10:
                    carry = 1
                    digits[i] = 0
                else: 
                    digits[i] = digit
                    carry = 0
                    break

        if carry == 1:
            digits.insert(0, 1)
            
        return digits

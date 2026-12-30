class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        if digits[-1] < 9:
            digits[-1] += 1
            return digits
        carry = 1
        res = []
        for digit in digits[::-1]:
            if carry == 0:
                res.append(digit)
                continue
            if digit == 9:
                res.append(0)
            else:
                digit += 1
                res.append(digit)
                print(res)
                carry = 0
        if carry:
            res.append(1)
        return res[::-1]
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            if len(stack) == 0:
                stack.append([i, temp])
            elif stack[-1][1] >= temp:
                stack.append([i, temp])
            else:
                while len(stack) > 0 and stack[-1][1] < temp:
                    stack_i, stack_temp = stack.pop()
                    diff = i - stack_i
                    res[stack_i] = diff
                stack.append([i, temp])
        return res
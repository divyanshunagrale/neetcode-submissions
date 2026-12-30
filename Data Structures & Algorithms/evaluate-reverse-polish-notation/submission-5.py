class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = list()
        for token in tokens:
            if token not in "+-*/":
                stack.append(int(token))
            if token == "+":
                x, y = stack.pop(), stack.pop()
                stack.append(x + y)
            if token == "-":
                x, y = stack.pop(), stack.pop()
                stack.append(y - x)
            if token == "*":
                x, y = stack.pop(), stack.pop()
                stack.append(x * y)
            if token == "/":
                x, y = stack.pop(), stack.pop()
                stack.append(int(y / x))
        return stack[0]
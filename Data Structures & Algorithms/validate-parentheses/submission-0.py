from typing import Any


class Stack:
    def __init__(self) -> None:
        self.items: list[Any] = []

    def push(self, item: Any) -> None:
        self.items.append(item)

    def size(self) -> int:
        return len(self.items)

    def peek(self) -> Any:
        if len(self.items) == 0:
            return None
        return self.items[-1]

    def pop(self) -> Any:
        if len(self.items) == 0:
            return None
        item = self.items[-1]
        del self.items[-1]
        return item


class Solution:
    def isValid(self, s: str) -> bool:
        stack = Stack()
        mapping = {')': '(', ']': '[', '}': '{'}

        for c in s:
            if c in mapping:
                if stack.size() > 0 and stack.peek() == mapping[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.push(c)
        if stack.size() == 0:
            return True
        return False









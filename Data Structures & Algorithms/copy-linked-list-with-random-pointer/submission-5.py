"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return
        node_map = dict()
        curr = head
        while curr:
            new = Node(curr.val)
            node_map[curr] = new
            curr = curr.next
        new_head = node_map[head]
        while head:
            curr = node_map[head]
            next, random = None, None
            if head.next:
                curr.next = node_map[head.next]
            if head.random:
                curr.random = node_map[head.random]
            head = head.next
        return new_head
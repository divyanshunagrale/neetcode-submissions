"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        nodes = dict()
        seen = set()
        queue = deque()
        queue.append(node)

        while queue:
            n = queue.popleft()
            if n in seen:
                continue
            for neighbor in n.neighbors:
                queue.append(neighbor)
            seen.add(n)
            nodes[n] = Node(val=n.val)

        for n in nodes:
            for neighbor in n.neighbors:
                nodes[n].neighbors.append(nodes[neighbor])

        return nodes[node]


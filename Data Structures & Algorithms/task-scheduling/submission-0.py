class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        heap = [-c for c in count.values()]
        heapq.heapify(heap)
        queue = deque() # (count, time_to_unblocked)
        time = 0

        while heap or queue:
            time += 1
            if heap:
                c = 1 + heapq.heappop(heap)
                if c < 0:
                    queue.append((c, time + n))
            if queue and queue[0][1] == time:
                heapq.heappush(heap, queue.popleft()[0])

        return time
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        maxheap = []

        for task in tasks:
            count[task] = 1 + count.get(task,0)

        for key,freq in count.items():
            maxheap.append(-freq)

        heapq.heapify(maxheap)
        time = 0
        q = deque()

        while maxheap or q:
            time+=1

            if maxheap:
                freq = 1+ heapq.heappop(maxheap)
                if freq:
                    q.append([freq,time + n])

            if q and q[0][1] == time:
                heapq.heappush(maxheap,q.popleft()[0])

        return time
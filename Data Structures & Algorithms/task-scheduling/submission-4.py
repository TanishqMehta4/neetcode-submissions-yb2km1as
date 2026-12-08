class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        maxheap = []

        for task in tasks:
            count[task] = 1 + count.get(task,0)

        for i,freq in count.items():
            heapq.heappush(maxheap,[-freq,0])

        time = 0 
        q = deque()

        while maxheap or q:
            time+=1

            if maxheap:
                freq,t = heapq.heappop(maxheap)
                freq+=1
                if freq:
                    q.append([freq,n+time])
                
            else:
                time = q[0][1]

            if q and q[0][1] == time:
                heapq.heappush(maxheap,q.popleft())
        
        return time
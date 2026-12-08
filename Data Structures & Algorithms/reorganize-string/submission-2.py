class Solution:
    def reorganizeString(self, s: str) -> str:
        count  = {}
        maxheap = []

        for c in s:
            count[c] = 1 + count.get(c,0)

        for val,freq in count.items():
            heapq.heappush(maxheap,[-freq,val,0])

        res = ""
        q = deque()
        time = 0

        while q or maxheap:
            time+=1
            if maxheap:
                freq,val,t = heapq.heappop(maxheap)
                if res and res[-1] == val:
                    return ""

                res += val
                freq += 1

                if freq:
                    q.append([freq,val,time + 1])


            if q and q[0][2] == time:
                heapq.heappush(maxheap,q.popleft())
        return res
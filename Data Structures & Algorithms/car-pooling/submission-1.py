class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key = lambda x:x[1])
        minheap = [] # [end,curPass]
        curPass = 0

        for t in trips:
            pas,start,end = t
            while minheap and minheap[0][0] <= start:
                curPass -= minheap[0][1]
                heapq.heappop(minheap)

            curPass += pas
            if curPass > capacity:
                return False 

            heapq.heappush(minheap,[end,pas])

        return True
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) ==1: 
            return stones[0]
        maxheap = []
        for stone in stones:
            maxheap.append(-stone)

        heapq.heapify(maxheap)

        while len(maxheap) > 1:
            a = -heapq.heappop(maxheap)
            b = -heapq.heappop(maxheap)

            if a==b:
                continue
            elif a>b:
                heapq.heappush(maxheap,b-a)
            else:
                heapq.heappush(maxheap,a-b)

        
        return -maxheap[0] if len(maxheap) ==1 else 0



class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxheap = []
        for n in nums:
            heapq.heappush(maxheap,-n)
        
        while k>0:
            k-=1
            val = heapq.heappop(maxheap)
            if k ==0:
                return -val






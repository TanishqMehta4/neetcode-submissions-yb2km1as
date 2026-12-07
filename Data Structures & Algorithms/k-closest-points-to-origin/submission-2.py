class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        minheap = []

        for point in points:

            dist = ((point[0])**2 + (point[1])**2)**0.5
            heapq.heappush(minheap,[dist,point])

        res = []
        while k>0:
            dist,point = heapq.heappop(minheap)
            res.append(point)
            k-=1

        return res
        
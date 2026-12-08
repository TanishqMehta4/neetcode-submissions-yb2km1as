class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        for i,t in enumerate(tasks):
            t.append(i)

        tasks.sort(key = lambda t:t[0])

        minheap =[]
        res = []
        i = 0
        time = tasks[0][0]

        while minheap or i <len(tasks):

            while i <len(tasks) and tasks[i][0] <= time:
                heapq.heappush(minheap,[tasks[i][1],tasks[i][2]])
                i+=1
            if minheap:
                pt,idx = heapq.heappop(minheap)
                res.append(idx)
                time += pt
            else:
                time = tasks[i][0]
        return res

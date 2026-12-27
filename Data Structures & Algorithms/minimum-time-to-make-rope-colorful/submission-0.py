class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        l = 0
        r = 1
        time  =0
        coloured = set()

        if len(colors) <= 1:
            return time

        while r < len(colors):
            if colors[l] ==colors[r]:
                time += min(neededTime[l],neededTime[r])
                if min(neededTime[l],neededTime[r]) == neededTime[l]:
                    coloured.add(l)
                    r+=1
                    while l in coloured:
                        l+=1
                else:
                    coloured.add(r)
                    r+=1
            else:
                l+=1
                if l in coloured:
                    while l in coloured:
                        l+=1
                r+=1

        return time
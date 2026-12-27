class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        delta = {}

        for src,dst in trust:
            delta[src] = delta.get(src,0) - 1
            delta[dst] = 1 + delta.get(dst,0)

        for person in range(1, n+1):
            if delta.get(person,0) == n-1:
                return person
        return -1

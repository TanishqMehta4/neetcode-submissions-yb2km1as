class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num,0)

        lst = [[] for _ in range(len(nums)+1)]


        for key,val in count.items():
            lst[val].append(key)
        res = []

        for l in range(len(lst) - 1, 0,-1):
            if len(res) == k:
                return res
            if lst[l]:
                res += lst[l]
    
        return res
            

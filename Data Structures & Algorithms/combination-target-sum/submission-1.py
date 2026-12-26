class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combo = []

        def dfs(start,total):
            if total == target:
                res.append(combo.copy())
                return
            elif start > len(nums) or total > target:
                return 
            else:
             for i in range(start,len(nums)):
                combo.append(nums[i])
                dfs(i,total+nums[i])
                combo.pop()
                

        dfs(0,0)
        return res
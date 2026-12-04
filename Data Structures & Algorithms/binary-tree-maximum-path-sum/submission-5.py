# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # total = root.val
        maxtotal = root.val

        def dfs(node):
            # nonlocal total
            nonlocal maxtotal
            
            if not node:
                return 0
            
            l = max(dfs(node.left),0)
            r = max(dfs(node.right),0)

            total = max(l,r) + node.val
            maxtotal = max(l + r + node.val,maxtotal)
            return total

        dfs(root)
        return maxtotal

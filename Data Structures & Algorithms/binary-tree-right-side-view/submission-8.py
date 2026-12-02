# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res = []

        q = [root]

        while q:
            qlen = len(q)
            # temp = []
            count = 0
            for _ in range(qlen):
                node = q.pop(0)
                if count == 0:
                    res.append(node.val)
                    count+=1
                if node.right:
                    q.append(node.right)
                if node.left:
                    q.append(node.left)
            
        return res
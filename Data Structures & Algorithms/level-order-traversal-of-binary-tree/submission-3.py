# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []
        q = [[root]]

        while q:

            lst1 = []
            lst2 = []
            node_list = q.pop(0)
            while node_list:
                node = node_list.pop(0)
                lst1.append(node.val)
                
                if node.left:
                    lst2.append(node.left)
                if node.right:
                    lst2.append(node.right)
            if lst2:
                q.append(lst2)
            if lst1:
                res.append(lst1)

        return res




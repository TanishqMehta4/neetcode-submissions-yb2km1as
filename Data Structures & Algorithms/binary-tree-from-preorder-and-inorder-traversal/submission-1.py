# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v:i for i,v in enumerate(inorder)}
        ptr = 0

        def build(l,r):
            nonlocal ptr
            if l>r:
                return 
            node_val = preorder[ptr]
            node = TreeNode(node_val)
            ptr += 1
            mid = idx[node_val]
            node.left = build(l,mid-1)
            node.right = build(mid+1,r)
            return node

        return build(0,len(inorder) - 1)

        


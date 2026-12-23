# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        ret = []
        def dfs(n: Optional[TreeNode]):
            if not n:
                return
            dfs(n.left)
            ret.append(n.val)
            dfs(n.right)
        
        dfs(root)
        return ret[k-1]
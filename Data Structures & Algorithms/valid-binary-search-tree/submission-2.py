# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(l, h: int, n: Optional[TreeNode]) -> bool:
            if not n:
                return True
            if not (l < n.val < h):
                return False

            return dfs(n.val, h, n.right) and dfs(l, n.val, n.left)

        return dfs(float("-inf"), float("inf"), root)
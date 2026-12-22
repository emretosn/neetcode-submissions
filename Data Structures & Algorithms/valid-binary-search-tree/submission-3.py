# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        q = collections.deque()
        q.append((float("-inf"), float("inf"), root))

        while q:
            l, h, n = q.popleft()
            if not (l < n.val < h):
                return False
            if n.left:
                q.append((l, n.val, n.left))
            if n.right:
                q.append((n.val, h, n.right))

        return True
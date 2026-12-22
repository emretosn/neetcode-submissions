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

        upL = [root]
        downL = []
        ret = []

        while upL:
            ret.append(upL)
            for n in upL:
                if n.left:
                    downL.append(n.left)
                if n.right:
                    downL.append(n.right)
            upL = downL
            downL = []
            
        for i, l in enumerate(ret):
            for j in range(len(l)):
                ret[i][j] = ret[i][j].val
        return ret
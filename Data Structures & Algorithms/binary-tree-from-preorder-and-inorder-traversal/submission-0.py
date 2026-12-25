# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        cInorder = {val: idx for idx, val in enumerate(inorder)}

        self.rIndex = 0
        def dfs(l, r: int) -> Optional[TreeNode]:
            if l > r:
                return None
            rootVal = preorder[self.rIndex]
            self.rIndex += 1
            root = TreeNode(rootVal)
            mid = cInorder[rootVal]
            root.left = dfs(l, mid-1)
            root.right = dfs(mid+1, r)
            return root
        
        return dfs(0, len(inorder)-1)
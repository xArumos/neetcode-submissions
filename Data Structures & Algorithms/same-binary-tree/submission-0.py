# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is not None and q is not None:
            if p.val == q.val:
                if p.left is None and q.left is None:
                    left = True
                elif p.left is None or q.left is None:
                    left = False
                else:
                    left = self.isSameTree(p.left, q.left)
                if p.right is None and q.right is None:
                    right = True
                elif p.right is None or q.right is None:
                    right = False
                else:
                    right = self.isSameTree(p.right, q.right)
                return left and right
            else:
                return False
        else:
            if p is None and q is None:
                return True
            else:
                return False
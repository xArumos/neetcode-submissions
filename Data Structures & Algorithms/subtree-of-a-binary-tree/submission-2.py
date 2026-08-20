# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSubtreeHelper(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is not None and subRoot is not None:
            if root.val == subRoot.val:
                if root.left is None and subRoot.left is None:
                    left = True
                elif root.left is None or subRoot.left is None:
                    # left = False
                    if root.left is None and subRoot.left is not None:
                        left = False
                    elif root.left is not None and subRoot.left is None:
                        if root.val == root.left.val:
                            left = self.isSubtreeHelper(root.left, subRoot)
                        else:
                            left = False
                else:
                    left = self.isSubtreeHelper(root.left, subRoot.left)
                    
                if root.right is None and subRoot.right is None:
                    right = True
                elif root.right is None or subRoot.right is None:
                    # right = False
                    if root.right is None and subRoot.right is not None:
                        right = False
                    elif root.right is not None and subRoot.right is None:
                        if root.val == root.right.val:
                            right = self.isSubtreeHelper(root.right, subRoot)
                        else:
                            right = False
                else:
                    right = self.isSubtreeHelper(root.right, subRoot.right)
                return left and right
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is not None and subRoot is not None:
            if self.isSubtreeHelper(root, subRoot):
                return True
            if root.left is not None:
                if self.isSubtree(root.left, subRoot):
                    return True
            if root.right is not None:
                if self.isSubtree(root.right, subRoot):
                    return True
            return False
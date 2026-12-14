# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subroot: Optional[TreeNode]) -> bool:

        if not root:
            return False
        if not subroot:
            return False

        
        if self.sameTree(root,subRoot):
            return True
        return (self.isSubtree(root.left,subRoot)) or (self.isSubtree(root.right,subRoot))


    def sameTree(self,root,subroot):
        if not subroot and not root:
            return True
            
        if root and subroot and subroot.val==root.val:
             return self.sameTree(root.left,subroot.left) and self.sameTree(root.right,subroot.right)

        return False
        
        
        
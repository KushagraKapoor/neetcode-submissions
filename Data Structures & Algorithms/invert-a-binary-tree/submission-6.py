# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        if root==None:
            return None
        
        if root.left==None and root.right==None:
            return root
        
        stk=[]
        stk.append(root)

        while stk:
            s=stk.pop()
            if s.left!=None or s.right!=None:
                temp=s.left
                s.left=s.right
                s.right=temp
            if s.left:
                stk.append(s.left)
            if s.right:
                stk.append(s.right)
        
        return root
                    



        
        return root
        
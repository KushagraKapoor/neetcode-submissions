# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if  not root:
            return []
        stk=[]
        stk.append(root)
        visited=[]


        while stk:
            qLen=len(stk)
            level=[]
            for i in range(qLen):
                node=stk.pop(0)
                if node:
                    level.append(node.val)
                    stk.append(node.left)
                    stk.append(node.right)
                
            if level:
                visited.append(level)

        
        return visited

        

        
            
        
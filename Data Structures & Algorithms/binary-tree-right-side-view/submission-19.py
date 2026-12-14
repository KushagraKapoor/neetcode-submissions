# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        visited=[]

        stk=[]
        stk.append(root)
        while stk:
            rightSide=None
            qLen=len(stk)
            for i in range(qLen):
                node=stk.pop(0)
                if node:
                    rightSide=node
                    stk.append(node.left)
                    stk.append(node.right)
            
            if rightSide:
                visited.append(rightSide.val)


        return visited


        
        
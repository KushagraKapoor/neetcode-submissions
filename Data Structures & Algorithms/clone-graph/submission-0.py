"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        old_to_new={}
        que=[node]
        old_to_new[node]=Node(node.val)

        while que:
            n=que.pop(0)

            for n1 in n.neighbors:
                if n1 not in old_to_new:
                    old_to_new[n1]=Node(n1.val)
                    que.append(n1)
            
                old_to_new[n].neighbors.append(old_to_new[n1])

        return old_to_new[node]
            
        


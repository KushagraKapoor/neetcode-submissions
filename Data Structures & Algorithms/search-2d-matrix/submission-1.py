class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        l1=[]

        for i in matrix:
            l1.append(i[-1])
        flag=0
        for i in range(len(l1)):
            if target<l1[i]:
                flag=l1[i]
                break
            if target==l1[i]:
                return True
        

        for i in matrix:
            if i[-1]==flag:
                l=0
                r=len(i)-1
                while l<=r:
                    mid=(l+r)//2
                    if i[mid]==target:
                        return True
                    if i[mid]>target:
                        r=mid-1
                    if i[mid]<target:
                        l=mid+1
                    
        
        return False

            
               
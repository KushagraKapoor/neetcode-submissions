class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        n1=numbers
        l=0
        r=len(numbers)-1


        while l<r:
            if (n1[l]+n1[r])==target:
                return[l+1,r+1]
            
            if n1[l]+n1[r]>target:
                r-=1
            if n1[l]+n1[r]<target:
                l+=1
        

        return [-1,-1]
            




        
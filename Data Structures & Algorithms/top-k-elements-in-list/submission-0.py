class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        dict1={}
        for i in range(0,len(nums)):
            dict1[nums[i]]=dict1.get(nums[i],0)+1


        a=[]
        for num,cnt in dict1.items():
            a.append([cnt,num])

        a.sort()
        res=[]
        while len(res)<k:
            res.append(a.pop()[1])

        return res
            


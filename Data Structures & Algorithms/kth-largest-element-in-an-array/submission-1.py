class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        if k==0:
            return -1

        nums=[-s for s in nums]

        heapq.heapify(nums)

        max_ele=-1
        
        for i in range(k):
            max_ele=heapq.heappop(nums)


        return max_ele*(-1)
         
        
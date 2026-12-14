class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        if k==0:
            return -1
        


        max_heap=[-s for s in nums]

        heapq.heapify(max_heap)
        

        for i in range(k):
            kth_val=heapq.heappop(max_heap)


        

        return -1*kth_val
        
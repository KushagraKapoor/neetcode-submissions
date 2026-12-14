from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        element_container = {}

        for i in nums:
            element_container[i] = element_container.get(i, 0) + 1

        element_container = sorted(element_container.items(), key=lambda x: x[1], reverse=True)

        arr1 = [x[0] for x in element_container]

        ans = []
        for i in range(0, k):
            ans.append(arr1[i])

        return ans
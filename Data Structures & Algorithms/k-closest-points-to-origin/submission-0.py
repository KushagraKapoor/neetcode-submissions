import heapq
from typing import List

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if k > len(points):
            return []


        dist = []
        for point in points:
            distance = point[0]**2 + point[1]**2
            heapq.heappush(dist, (distance, point))


        res = []
        for _ in range(k):
            _, closest_point = heapq.heappop(dist)
            res.append(closest_point)

        return res

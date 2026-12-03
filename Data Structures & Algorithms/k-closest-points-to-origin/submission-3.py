class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = [((x**2 + y**2), [x, y]) for x, y in points]
        heapq.heapify(dist)

        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(dist)[1])
        return ans
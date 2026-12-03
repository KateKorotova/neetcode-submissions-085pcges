class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        if len(stones) < 2:
            return stones[0]

        heap = [-i for i in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)
            new_stone = abs(abs(x) - abs(y))
            if new_stone != 0:
                heapq.heappush(heap, -new_stone)
        ans = 0
        if heap:
            ans = -heap[0]
        return ans



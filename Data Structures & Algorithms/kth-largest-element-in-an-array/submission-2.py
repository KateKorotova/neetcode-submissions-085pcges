class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        place = len(nums) - k
        heapq.heapify(nums)
        for _ in range(place):
            heapq.heappop(nums)
        return nums[0]
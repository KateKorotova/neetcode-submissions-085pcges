class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def get_hours(piles, k):
            return sum(math.ceil(i/k) for i in piles)
        
        l, r = 1, max(piles)
        ans = float('inf')
        while l <= r:
            k = (l+r)//2
            hours = get_hours(piles, k)
            if hours > h:
                l = k + 1
            if hours <= h:
                ans = min(ans, k)
                r = k - 1
        return ans



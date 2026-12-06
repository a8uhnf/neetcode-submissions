import math

class Solution:
    def days_need(self, piles: List[int], k: int) -> int:
        ans = 0
        for i in piles:
            ans += math.ceil(i/k)

        return ans

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        ans = 100000000
        lo, hi = 1, 0
        for i in piles:
            hi = max(hi, i)

        while lo <= hi:

            k = lo + (hi-lo) // 2
            d = self.days_need(piles, k)

            if d <= h:
                hi = k -1
                ans = k
            else:
                lo = k + 1

        return ans
        
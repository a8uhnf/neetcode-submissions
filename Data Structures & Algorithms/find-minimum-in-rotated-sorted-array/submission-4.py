class Solution:
    def findMin(self, nums: List[int]) -> int:
        ans = 10000000000
        hi, lo = len(nums), 0
        last = nums[-1]

        while lo < hi:
            mid = lo + (hi - lo) // 2
            print(f"mid: {mid}")
            tmp = nums[mid]
            ans = min(tmp, ans)
            # if tmp
            if tmp > last:
                lo = mid +1
            else:
                hi = mid -1
        ans = min(nums[lo], ans)
        return ans

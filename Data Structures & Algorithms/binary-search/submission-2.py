class Solution:
    def search(self, nums: List[int], target: int) -> int:
        ans = -1
        i, j = 0, len(nums) - 1
        
        while i <= j:
            mid = int(i + (j-i) // 2)
            tmp = nums[int(mid)]
            if tmp == target:
                return mid
            elif tmp >= target:
                j = mid - 1
            else:
                i = mid + 1
        
        return ans

        
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = []
        suf = []
        ll = len(nums)
        pre = [0] * ll
        suf = [0] * ll
        
        pre[0] = nums[0]
        for i in range(1, len(nums)):
            # print(nums[i], i)
            pre[i] = pre[i-1] * nums[i]
        
        # print(pre)
        
        m = nums[ll-1]
        suf[ll-1] = m
        for i in range(len(nums)-2, -1, -1):
            suf[i] = suf[i+1] * nums[i]
        
        # print(suf)
        ans = []
        for i in range(0, ll):
            if i == 0:
                ans.append(suf[1])
            elif i == ll-1:
                ans.append(pre[i-1])
            else:
                ans.append(pre[i-1] * suf[i+1])

        return ans
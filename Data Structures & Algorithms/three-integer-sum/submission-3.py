class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        check = {}
        index_check = {}
        value_check = {}

        nums.sort()
        ans = []
        for k, v in enumerate(nums):
            if v not in check:
                check[v] = []
                
            check[v].append(k)

        i, j = 0, len(nums) -1
        cnt = 0
        print(nums)

        for i in range(0, len(nums)):

            for j in range(i+1, len(nums)):
                a, b, c = nums[i], nums[j], 0 
                c = 0- (a+b)
                tmp = [a, b, c]
                tmp.sort()
                if c in check and tuple(tmp) not in value_check:
                    for k in check[c]:
                        if k != i and k != j:
                            ans.append(tmp)
                            value_check[tuple(tmp)] = 1
                            break

                    

                    # break
                
                


        return ans
        
        
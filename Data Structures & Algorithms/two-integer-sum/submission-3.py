class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        arr = [1002,1002]
        # i, j = 0, len(nums)-1

        for k, v in enumerate(nums):
            d = target - v
            print(f"k: {k}, v:{v}, d:{d}")
            if d in h:
                if len(arr) != 0:
                    if arr[0] > k:
                        n1, n2 = k, h[d]
                        if n1 > n2:
                            n1, n2 = n2, n1 
                        arr[0], arr[1] = n1, n2
                        # arr[1] = nn
            h[v] = k
            print(h[v])
                
            
        return arr

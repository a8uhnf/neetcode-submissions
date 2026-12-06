class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        i, j = 0, len(heights) -1
        ans = ((j - i)) * min(heights[i], heights[j])
        while i < j:
            a, b = heights[i], heights[j]
            ans = max((j-i) * min(a,b), ans)
            if a > b:
                j -= 1
            else:
                i += 1


        return ans


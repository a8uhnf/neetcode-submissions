class Solution:
    def trap(self, height: List[int]) -> int:
        l = len(height)
        left_max = [0] * l
        right_max = [0] * l
        for i in range(0, len(height)):
            if i == 0:
                left_max[i] = height[i]
            else:
                left_max[i] = max(left_max[i-1], height[i])

        for i in range(len(height) - 1, -1, -1):
            # print(i)
            if i == len(height) - 1:
                right_max[i] = height[i]
            else:
                right_max[i] = max(right_max[i+1], height[i])

        # print(left_max, right_max)

        ans = 0
        for i in range(0, l):
            if i == 0 or i == len(height) - 1:
                continue
            else:
                mn = min(right_max[i+1], left_max[i-1])
                if mn > height[i]:
                    # print(f"Hello World: #{i}: {height[i]} - {mn}")
                    ans += (mn - height[i])


        return ans
        
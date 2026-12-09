class data:
    value = 0
    index = 0
    def __init__(self, value: int, index: int):
        self.value = value
        self.index = index

    def set(self, value: int, index: int):
        self.value = value
        self.index = index

class Solution:

    def binary_search(self, nums: List[int]) -> data:

        hi, lo = len(nums) - 1, 0
        index = 0
        mini = 10000000000
        last = nums[-1]
        first = nums[0]

        while lo < hi:

            mid = lo +(hi-lo) // 2
            mid_value = nums[mid]

            if mid_value < mini:
                mini = mid_value
                index = mid
            
            if mid_value > last:
                lo = mid + 1
            else:
                hi = mid -1
        
        if nums[lo] <= mini:
            mini = nums[lo]
            index = lo

        # print(f"index: {index} || mini: {mini}")
        return data(mini, index)


    def search(self, nums: List[int], target: int) -> int:
        mini = 10000000
        hi, lo = len(nums) -1, 0
        last = nums[-1]
        first = nums[0]
        
        mini = data(mini, 0)

        mid_point = self.binary_search(nums)
        # print(f"mid_point.index: {mid_point.index} mid_point.value: {mid_point.value}")

        if mid_point.value == target:
            return mid_point.index
        elif mid_point.value <= target and last >= target:
            lo = mid_point.index
        else:
            hi = mid_point.index
                
        
        while lo < hi:

            mid = lo + (hi - lo) // 2
            mv = nums[mid]

            # print(f"mid: {mid} mv: {mv} lo: {lo} hi: {hi}")
            if mv == target:
                return mid
            elif mv >= target:
                hi = mid -1
            else:
                lo = mid + 1
        if nums[lo] == target:
            return lo
        return -1




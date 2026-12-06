func maxSubArray(nums []int) int {
    curSum := 0
    maxSum := nums[0]

    for _, v := range nums {
        curSum = max(curSum, 0) 
        curSum += v
        maxSum = max(maxSum, curSum)
    }

    return maxSum
}

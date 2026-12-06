func twoSum(nums []int, target int) []int {
    mp := make(map[int]int)

    for k, v := range nums {
        mp[v] = k
    }

    for k, v := range nums {
        d := target - v
        if value, ok := mp[d]; ok  && k != value{
            return []int{k, value}
        }
    }
    return []int{0,0}
}

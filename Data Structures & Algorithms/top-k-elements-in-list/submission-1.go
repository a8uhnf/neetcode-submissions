func topKFrequent(nums []int, k int) []int {
    mp := make(map[int]int)
    count := [10001][]int{}

    // fmt.Println(count)
    for _, v := range nums {
        mp[v]++
    }

    for k, v := range mp {
        count[v] = append(count[v],k)
    }

    ret := []int{}

    for i := 1000; i>=1; i-- {
        if len(count[i]) >= 1 {
            ret = append(ret,count[i]...)
        } 
        if len(ret) >= k {
            return ret
        }
    }


    return ret
}

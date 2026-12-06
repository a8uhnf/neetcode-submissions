func productExceptSelf(nums []int) []int {
    // m := 1
    pre := [1001]int{}
    post := [1001]int{}
    l := len(nums)-1
    
    pre[0] = nums[0]

    for i := 1; i <len(nums); i++ {
        pre[i] = pre[i-1] * nums[i]
    }
    
    post[l] = nums[l]
    for i := l-1; i >=0; i-- {
        post[i] = post[i+1] * nums[i]
    }
    fmt.Println(post)

    ret := []int{}
    for k, _ := range nums {
        if k == 0 {
            ret = append(ret, post[1])
        } else if k == l {
            ret = append(ret, pre[l-1])
        } else {
            ret = append(ret, pre[k-1] * post[k+1])
        }
        
    }

    return ret
}

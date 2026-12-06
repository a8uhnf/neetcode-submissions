type Anagram struct {
    index int
    str string
    mp map[string]int
}

func groupAnagrams(strs []string) [][]string {
    mp := make(map[[26]int][]string)
    
    fmt.Println(mp)
    for _, v := range strs {
        tmp := [26]int{}
        for _, vv := range v {
            tmp[vv-97]++
        }
        mp[tmp] = append(mp[tmp], v)
    }

    ret := [][]string{}
    for _, v := range mp {
        ret = append(ret, v)
    }

    

    return ret
}

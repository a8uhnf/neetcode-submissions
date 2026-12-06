func isAnagram(s string, t string) bool {
    mp1 := make(map[string]int)

    for _, v := range s {
        mp1[string(v)]++
    }
    for _, v := range t {
        mp1[string(v)]--
    }

    for _, v := range mp1 {
        if v != 0 {
            return false
        }
    }
    
    return true
}

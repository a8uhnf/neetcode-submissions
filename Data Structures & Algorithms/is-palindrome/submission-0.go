func isPalindrome(s string) bool {
    str := strings.ReplaceAll(s, " ", "")
    str = strings.ToLower(str)

    final := ""

    for _, v:= range str {
        if unicode.IsLetter(v) || unicode.IsDigit(v) {
            final += string(v)
        }
    }
    i := 0
    j := len(final)-1
    fmt.Println(final)
    for {
        if i>j {
            break
        }

        if string(final[i]) != string(final[j]) {
            return false
        } 
        i++
        j--
    }

    return true
}

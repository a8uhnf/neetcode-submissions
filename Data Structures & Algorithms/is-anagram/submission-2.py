class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h1, h2 = {}, {}

        for i in s:
            h1[i] = h1.get(i, 0) + 1

        for i in t:
            h2[i] = h2.get(i, 0) +1
        p = s + t
        for i in p:
            if i in h2 and i in h1 and h1[i] == h2[i]:
                continue
            else: 
                return False
        return True


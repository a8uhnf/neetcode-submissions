class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        chk = {}
        # ans.append(["hello"])
        for i in strs:
            tmp = sorted(i)
            s = "".join(tmp)
            
            if s not in chk:
                chk[s] = []
            # else:
            #     chk[s].append(i)
            chk[s].append(i)

        for i in chk:
            # print(i)
            # print(chk[i])
            ans.append(chk[i])

        return ans
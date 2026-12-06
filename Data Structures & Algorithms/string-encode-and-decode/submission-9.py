class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = ""
        for i in range(0, len(strs)):
            ret += strs[i]
            if strs[i] == "":
                ret += "."
            if i < len(strs) - 1:
                ret += "\n"
        print(f"ret: {ret}")
        
        return ret
    def decode(self, s: str) -> List[str]:
        rr = s.split("\n")
        print(rr)
        if len(s) == 0:
            return []
        for k, i in enumerate(rr):
            if i == ".":
                rr[k] = ''
        print(f"rr: {rr}")
        return rr

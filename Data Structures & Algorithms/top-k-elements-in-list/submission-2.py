class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = []
        count = {}
        for i in nums:
            if i not in count:
                count[i] = 0
            count[i] += 1

        cc = []

        for kk, v in count.items():
            cc.append({
                "number": kk,
                "count": v
            })
        cc.sort(key=lambda c: c["count"] )
        
        l = len(cc) - 1
        for i in range(0, k):
            ans.append(cc[l]["number"])
            l -=1
        # sorted(ans)
        return ans
class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        o_r = len(matrix)
        o_c = len(matrix[0])
        ans = [[0 for _ in range(o_r)] for _ in range(o_c)]
        for i in range(0, o_r):
            
            for j in range(0, o_c):
                ans[j][i] = matrix[i][j]

        return ans

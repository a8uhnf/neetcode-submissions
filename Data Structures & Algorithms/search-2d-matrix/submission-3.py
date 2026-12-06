class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row, col = len(matrix), len(matrix[0])
        hi, lo = len(matrix) * len(matrix[0]) -1, 0


        while lo <= hi:
            print(f"hello {hi} {lo}")
            mid = lo + (hi - lo) // 2
            r, c = int(mid/ col) , mid % col 
            
            tmp = matrix[r][c]
            print(f"r: {r} c: {c} mid: {mid}")
            if tmp == target:
                return True
            elif tmp >= target:
                hi = mid - 1
            else: 
                lo = mid + 1
        
        return False
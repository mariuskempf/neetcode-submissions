class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        row0_has_zero = False
        col0_has_zero = False

        # m - number of rows
        # n - numer of cols
        m, n = len(matrix), len(matrix[0])

        ### 1. Check if first row/col have a zero themselves
        
        # Check all entries (rows) in first colum
        for idx in range(m):
            if matrix[idx][0] == 0:
                col0_has_zero = True
        # Check all entries (cols) for first row
        for idx in range(n):
            if matrix[0][idx] == 0:
                row0_has_zero = True
        
        ### 2. Go through sub-matrix and mark each row/col that has a zero
        ### using row/col 0 to keep track

        # go through all element in sub-matrix
        for i in range(1, m):
            for j in range(1, n):
                
                # check if value is zero
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0

        ### 3. Now set elements in sub-matrix zero
        for i in range(1, m):
            for j in range(1, n):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
        
        ### 4. Handle first row/col based on initial markers
        if row0_has_zero:
            for idx in range(n):
                matrix[0][idx] = 0
        if col0_has_zero:
            for idx in range(m):
                matrix[idx][0] = 0
    






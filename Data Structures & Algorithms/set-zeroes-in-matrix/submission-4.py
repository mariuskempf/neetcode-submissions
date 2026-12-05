class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        m, n = len(matrix), len(matrix[0])

        first_row_has_zero = False
        first_col_has_zero = False

        for row in range(m):
            if matrix[row][0] == 0:
                first_col_has_zero = True
        for col in range(n):
            if matrix[0][col] == 0:
                first_row_has_zero = True

        # Check Sub-Matrix
        for row in range(1, m):
            for col in range(1, n):
                element = matrix[row][col]

                if element == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0 
            
        # Mark rows/col in sub-matrix zero
        for row in range(1, m):
            for col in range(1, n):
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    # set element zero
                    matrix[row][col] = 0

        
        # now check first row an first col
        if first_row_has_zero:
            for col in range(n):
                matrix[0][col] = 0
        if first_col_has_zero:
            for row in range(m):
                matrix[row][0] = 0

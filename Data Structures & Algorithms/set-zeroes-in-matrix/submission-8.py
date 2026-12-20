class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        m = len(matrix)     # rows
        n = len(matrix[0])  # cols

        first_row_has_zeros = False
        first_col_has_zeros = False
        
        ### First Row & Col
        
        # go through first row
        for col in range(n):
            if matrix[0][col] == 0:
                first_row_has_zeros = True
        for row in range(m):
            if matrix[row][0] == 0:
                first_col_has_zeros = True

        ### Sub-Matrix
        # mark zeros
        for row in range(1, m):
            for col in range(1, n):
                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0
        # set zero
        for row in range(1, m):
            for col in range(1, n):
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

        ### First Row & Col
        if first_row_has_zeros:
            for col in range(n):
                matrix[0][col] = 0
        if first_col_has_zeros:
            for row in range(m):
                matrix[row][0] = 0

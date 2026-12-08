class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:


        # use first row and colum as marker for if they contain a zero value or not
        # first we need to identify though if the first row and column contain zeros
        # themselves

        m = len(matrix)     # number of rows
        n = len(matrix[0])  # number of columns

        first_row_has_zero = False
        first_col_has_zero = False

        ### 1. Check if 1st row & col have zero

        # Check first row (n cols in firsts row)
        for col in range(n):
            if matrix[0][col] == 0:
                first_row_has_zero = True
        
        # Check first col (m rows in first column)
        for row in range(m):
            if matrix[row][0] == 0:
                first_col_has_zero = True
        

        ### 2. Go through sub-matrix
        for row in range(1, m):
            for col in range(1, n):
                if matrix[row][col] == 0:
                    # Set markers
                    matrix[row][0] = 0
                    matrix[0][col] = 0


        ### 3. Go through sub matrix and set rows & columns zero
        for row in range(1, m):
            for col in range(1, n):
                if matrix[0][col] == 0 or matrix[row][0] == 0:
                    matrix[row][col] = 0 # set element zero
        
        ### 3. Null 1st row/col if they where marked as such
        if first_row_has_zero:
            for col in range(n):
                matrix[0][col] = 0
        if first_col_has_zero:
            for row in range(m):
                matrix[row][0] = 0

        
        
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        # # collect all row/col idx which contain a zero
        # zero_rows = set()
        # zero_cols = set()

        # # Pass 1: go through matrix and identify rows/columns with zeros
        # for row in range(len(matrix)):
        #     for col in range(len(matrix[0])):

        #         number = matrix[row][col]
        #         if number == 0:
        #             zero_rows.add(row)
        #             zero_cols.add(col)

        # # Pass 2: Update rows/columns and set to zero
        # for row in range(len(matrix)):
        #     for col in range(len(matrix[0])):
        #         if row in zero_rows or col in zero_cols:
        #             matrix[row][col] = 0
        

        m, n = len(matrix), len(matrix[0])

        # check first row & column fo zeros and set markers
        first_row_has_zeros = False
        first_col_has_zeros = False

        for col in range(n):
            if matrix[0][col] == 0:
                first_row_has_zeros = True
                break
        for row in range(m):
            if matrix[row][0] == 0:
                first_col_has_zeros = True
                break
        
        # 1. Pass:
        # Go through submatrix and set first row/col to zero as marker
        for row in range(1, m):
            for col in range(1, n):
                if matrix[row][col] == 0:
                    matrix[0][col] = 0
                    matrix[row][0] = 0

        # 2. Pass:
        # Go through submatrix and set elements in marked rows/cols to zero
        for row in range(1, m):
            for col in range(1, n):
                if matrix[0][col] == 0 or matrix[row][0] == 0:
                    matrix[row][col] = 0
        
        # Mark 1. row/col according to the markers
        if first_row_has_zeros:
            for col in range(n):
                matrix[0][col] = 0
        if first_col_has_zeros:
            for row in range(m):
                matrix[row][0] = 0

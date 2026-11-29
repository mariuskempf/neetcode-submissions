class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # three lists of hashsets (rows, columns, subgrid)
        row_sets = [set() for _ in range(9)]
        col_sets = [set() for _ in range(9)]

        # 3x3 subgrids --> 2dim array (matrix)
        subgrid_set = [[set()for _ in range(3)] for _ in range(3)] 

        for row in range(9):
            for col in range(9):

                number = board[row][col]
                if number == ".":
                    continue # skip empty fields

                # check row
                if number in row_sets[row]:
                    return False
                # check column
                if number in col_sets[col]:
                    return False
                # check subgrid
                if number in subgrid_set[row // 3][col // 3]:
                    return False

                row_sets[row].add(number)
                col_sets[col].add(number)
                subgrid_set[row // 3][col // 3].add(number)
        
        return True
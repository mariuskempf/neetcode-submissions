class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = [set() for _ in range(0,9)]
        cols = [set() for _ in range(0,9)]

        # rows = []
        # for _ in range(3):
        #     rows.append(set())

        fields = [[set() for _ in range(3)] for _ in range(3)]

        # Go through all elements and check if they are in the corresponding set already
        # e.g. element ij is in rows[i] and cols[j]
        # same for the subset/field of course

        for row  in range(0,9):
            for col in range(0,9):

                value = board[row][col]

                if value == ".":
                    continue # skip empty fields

                if value in rows[row]:
                    return False # violation as alerady seen in that row
                if value in cols[col]:
                    return False # violation as alerady seen in that col
                if value in fields[row // 3][col // 3]: # integer division 8 // 3 = 2 or 2 // 3 = 0
                    return False # violation as alerady seen in that col

                # Add value to sets as not seen before
                rows[row].add(value)
                cols[col].add(value)
                fields[row // 3][col // 3].add(value)
        
        # After going through everything and no violation - the board is valid
        return True
                



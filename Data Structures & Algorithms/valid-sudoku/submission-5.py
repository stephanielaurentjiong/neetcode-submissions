class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = defaultdict(set)
        col_set = defaultdict(set)
        box_set = defaultdict(set)

        for row in range(9):
            for cell in range(9):
                current_element = board[row][cell]
                
                if current_element == ".":
                    continue

                box_idx_r = row // 3
                box_idx_c = cell // 3

                if current_element in row_set[row] or current_element in col_set[cell] or current_element in box_set[(box_idx_r, box_idx_c)]:
                    return False
                
                row_set[row].add(current_element)
                col_set[cell].add(current_element)
                box_set[(box_idx_r, box_idx_c)].add(current_element)
            
        return True
        # Check row for duplicate
        # Using hash set
        # Key: row index
        # Value: each row's set of values

        # Check col for duplicate
        # Using hash set
        # Key: col index
        # Value: each col's set of values

        # Check for each 3x3 box
        # Key: box coordinate (r //3, c // 3)
        # Loop every cell
        # Value: each col's set of values

        
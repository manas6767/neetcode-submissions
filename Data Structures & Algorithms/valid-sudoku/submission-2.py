class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        row = defaultdict(set)
        # if we try to add smthn toi row[r], it will check it r is threre,
        # if not , then it will create a new set for r
        col = defaultdict(set)
        square = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                
                if (board[r][c] in row[r]or board[r][c] in col[c] or board[r][c] in square[(r // 3, c // 3)]):
                    return False
                
                row[r].add(board[r][c])
                col[c].add(board[r][c])
                square[(r // 3,c // 3)].add(board[r][c])
        return True

                


        

                




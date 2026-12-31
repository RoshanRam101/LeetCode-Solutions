class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        """
        3 sets
        1. 1 set for rows
        1. 1 set for columns
        1. 1 set for every square 
        """
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board[0])):
                num = board[r][c]
                if num == ".":
                    continue
                if num in rows[r] or num in cols[c] or num in boxes[(r//3, c//3)]:
                    return False
                else:
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[(r//3, c//3)].add(num)
        return True
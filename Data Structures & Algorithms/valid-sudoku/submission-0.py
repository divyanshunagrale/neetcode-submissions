class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {i: set() for i in range(9)}
        cols = {i: set() for i in range(9)}
        boxes = {i: set() for i in range(9)}

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                box = (r // 3) * 3 + (c // 3)
                if val == ".":
                    continue
                if val in rows[r]:
                    print(f"fail row {r}")
                    return False
                if val in cols[c]:
                    print(f"fail col {c}: {board[r][c]}")
                    return False
                if val in boxes[box]:
                    print(f"fail box {box}")
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)
        
        return True


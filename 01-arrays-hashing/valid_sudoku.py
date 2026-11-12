"""
Problem: Valid Sudoku  (https://leetcode.com/problems/valid-sudoku/)

Brute force: three separate passes (every row, then every column, then every 3x3 box),
             each with a fresh set. Works, just three loops doing the same check.
Better idea: one pass with 27 sets: one per row, one per column, one per box.
             For each digit, look in its row set, column set and box set; already there -> invalid.
             Box number = (r // 3) * 3 + (c // 3) -> 0..8, left to right, top to bottom
             (r // 3 picks the band of boxes, c // 3 picks the box inside that band).
             Only filled cells are checked; the board doesn't have to be solvable.

Time:  O(81) = O(1)  the board is always 9x9 (O(n^2) for an n x n board)
Space: O(81) = O(1)  each digit sits in 3 sets, so 243 entries at most
"""


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]


        for r in range(9):
            for c in range(9):

                num = board[r][c]

                if(num == "."):
                    continue

                box_index = (r // 3) * 3 + (c // 3)

                if (num in rows[r] or
                    num in cols[c] or
                    num in boxes[box_index]):
                    return False

                rows[r].add(num)
                cols[c].add(num)
                boxes[box_index].add(num)

        return True


if __name__ == "__main__":
    sol = Solution()
    example = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
               "7...2...6", ".6....28.", "...419..5", "....8..79"]
    print(sol.isValidSudoku([list(row) for row in example]))     # expected: True  (LeetCode example 1)

    two_eights = ["83..7...."] + example[1:]                      # top-left 5 changed to 8
    print(sol.isValidSudoku([list(row) for row in two_eights]))  # expected: False (two 8s in the top-left box)

    box_only = ["1........", ".1......."] + ["........."] * 7      # same box, different row and column
    print(sol.isValidSudoku([list(row) for row in box_only]))    # expected: False (only the box check catches it)

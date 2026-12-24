"""
Problem: Search a 2D Matrix  (https://leetcode.com/problems/search-a-2d-matrix/)

Brute force: look at every cell -> rows x columns looks.
Better idea: every row is sorted and each row starts after the previous one ends, so first
             binary search for the ROW whose first and last numbers surround the target, then
             binary search inside that one row.

Time:  O(log m + log n)  m rows, n columns: one binary search over the rows, then one inside a single row
                         (the inner while runs for one row only and then returns: add, don't multiply)
Space: O(1)              a few indexes
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:


        row_start = 0 
        row_end = len(matrix) - 1

        while row_start <= row_end:
            mid_row = (row_start+row_end) //2


            if target < matrix[mid_row][0]:
                row_end = mid_row-1  

            elif target > matrix[mid_row][-1]:
                row_start = mid_row+1  
            
            else:
                col_start = 0
                col_end = len(matrix[0]) -1

                while col_start <= col_end:

                    mid_col = (col_start + col_end) // 2

                    if(target == matrix[mid_row][mid_col]):
                        return True
                    
                    elif(target < matrix[mid_row][mid_col]):
                        col_end = mid_col-1
                    
                    else:
                        col_start = mid_col+1
                    
                return False
                
        return False


if __name__ == "__main__":
    sol = Solution()
    grid = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    print(sol.searchMatrix(grid, 3))     # expected: True
    print(sol.searchMatrix(grid, 13))    # expected: False  (row 1 surrounds 13, but it isn't there)
    print(sol.searchMatrix(grid, 60))    # expected: True   (the last cell)
    print(sol.searchMatrix(grid, 0))     # expected: False  (smaller than everything)
    print(sol.searchMatrix(grid, 61))    # expected: False  (bigger than everything)
    print(sol.searchMatrix([[5]], 5))    # expected: True   (one cell)

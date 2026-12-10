class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row, col = len(matrix), len(matrix[0])
        L, R = 0, row*col-1

        while L <= R: 
            mid = (L + R) // 2

            # convert to 2D indices and read the val
            val = matrix[mid // col][mid % col]

            if target < val:
                R -= 1
            elif target > val:
                L += 1
            else:
                return True
            
        return False

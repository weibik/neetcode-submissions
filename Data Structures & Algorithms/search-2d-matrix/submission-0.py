class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # matrix = [[1, 2, 3, 4], [10, 11, 12, 13], [14, 20, 30, 40]]

        for i, row in enumerate(matrix):
            l, r = 0, len(row) - 1

            while l <= r:
                m = (l + r) // 2
                curr = matrix[i][m]

                if curr == target:
                    return True
                elif curr < target:
                    l = m + 1
                else:
                    r = m - 1


        return False
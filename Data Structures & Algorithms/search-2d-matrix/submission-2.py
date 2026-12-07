class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for row in matrix:

            left_num = row[0]
            right_num = row[-1]

            if left_num <= target and target <= right_num:
                l = 0
                r = len(row) - 1

                while l <= r:
                    mid = (l + r) // 2
                    if row[mid] == target:
                        return True
                    elif row[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
                
                return False
        return False
                    
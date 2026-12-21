"""
LeetCode 240. Search a 2D Matrix II (搜索二维矩阵 II)

编写一个高效的算法来搜索 m x n 矩阵 matrix 中的一个目标值 target。该矩阵具有以下特性：
    - 每行的元素从左到右升序排列。
    - 每列的元素从上到下升序排列。

示例 1:
    输入: matrix = [[1, 4, 7, 11, 15],
                    [2, 5, 8, 12, 19],
                    [3, 6, 9, 16, 22],
                    [10, 13, 14, 17, 24],
                    [18, 21, 23, 26, 30]], target = 5
    输出: true

示例 2:
    输入: matrix = [[1, 4, 7, 11, 15],
                    [2, 5, 8, 12, 19],
                    [3, 6, 9, 16, 22],
                    [10, 13, 14, 17, 24],
                    [18, 21, 23, 26, 30]], target = 20
    输出: false

约束:
    - m == matrix.length
    - n == matrix[i].length
    - 1 <= n, m <= 300
    - -10^9 <= matrix[i][j] <= 10^9
    - 每行的所有元素从左到右升序排列
    - 每列的所有元素从上到下升序排列
    - -10^9 <= target <= 10^9
"""

from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
        从「右上角」出发，利用行列都有序的特性，每次排除一行或一列。

        思路:
            - 右上角的数：是它所在「行」的最大值，也是它所在「列」的最小值。
            - 若当前数 > target，说明这一列下面的数都更大，整列排除，向左移动一列。
            - 若当前数 < target，说明这一行左边的数都更小，整行排除，向下移动一行。
            - 相等则找到；走出矩阵边界则不存在。

        时间复杂度: O(m + n)，最多走 m 行 + n 列
        空间复杂度: O(1)
        """
        m = len(matrix)
        n = len(matrix[0])
        # 从右上角开始
        row, col = 0, n - 1

        # 在矩阵范围内移动
        while row < m and col >= 0:
            cur = matrix[row][col]
            if cur == target:
                return True
            elif cur > target:
                # 当前值太大，这一列都更大，向左移
                col -= 1
            else:
                # 当前值太小，这一行都更小，向下移
                row += 1

        # 走出边界仍未找到
        return False

        # 方法二：对每一行做二分查找，时间 O(m log n)
        # for row in matrix:
        #     left, right = 0, len(row) - 1
        #     while left <= right:
        #         mid = left + (right - left) // 2
        #         if row[mid] == target:
        #             return True
        #         elif row[mid] < target:
        #             left = mid + 1
        #         else:
        #             right = mid - 1
        # return False


if __name__ == "__main__":
    solution = Solution()

    matrix = [
        [1, 4, 7, 11, 15],
        [2, 5, 8, 12, 19],
        [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24],
        [18, 21, 23, 26, 30],
    ]

    # 示例 1
    print(solution.searchMatrix(matrix, 5))
    assert solution.searchMatrix(matrix, 5) is True

    # 示例 2
    print(solution.searchMatrix(matrix, 20))
    assert solution.searchMatrix(matrix, 20) is False

    # 补充：target 比矩阵最小值还小
    print(solution.searchMatrix([[1, 3], [5, 7]], 0))
    assert solution.searchMatrix([[1, 3], [5, 7]], 0) is False

    print("所有测试用例通过 ✅")

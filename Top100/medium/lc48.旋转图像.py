"""
LeetCode 48. Rotate Image (旋转图像)

给定一个 n × n 的二维矩阵 matrix 表示一个图像，请你将图像顺时针旋转 90 度。

你必须在「原地」旋转图像，这意味着你需要直接修改输入的二维矩阵，
请不要使用另一个矩阵来旋转图像。

示例 1:
    输入: matrix = [[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]]
    输出: [[7, 4, 1],
           [8, 5, 2],
           [9, 6, 3]]

示例 2:
    输入: matrix = [[5, 1, 9, 11],
                    [2, 4, 8, 10],
                    [13, 3, 6, 7],
                    [15, 14, 12, 16]]
    输出: [[15, 13, 2, 5],
           [14, 3, 4, 1],
           [12, 6, 8, 9],
           [16, 7, 10, 11]]

约束:
    - n == matrix.length == matrix[i].length
    - 1 <= n <= 20
    - -1000 <= matrix[i][j] <= 1000
"""

from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # 方法一：
        # 1.先交换i 与 n-1-i 行 （上下翻转）
        n = len(matrix)
        for i in range(n // 2):
            tmp = matrix[i]
            matrix[i] = matrix[n - 1 - i]
            matrix[n - 1 - i] = tmp
        # 2.沿主对角线交换
        for i in range(n):
            for j in range(i + 1, n):
                tmp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = tmp

        # 方法二：

        """
        原地顺时针旋转 90 度，分两步完成：

        1. 沿主对角线转置（matrix[i][j] 与 matrix[j][i] 交换）。
        2. 每一行反转。

        时间复杂度: O(n^2)
        空间复杂度: O(1)（原地操作，仅使用常数级额外空间）
        """
        n = len(matrix)

        # 第一步：转置矩阵（沿主对角线翻转）
        # for i in range(n):
        #     for j in range(i + 1, n):
        #         matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # # 第二步：左右反转每一行的元素
        # for row in matrix:
        #     row.reverse()


if __name__ == "__main__":
    solution = Solution()

    matrix1 = [[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]]
    solution.rotate(matrix1)
    print(matrix1)
    assert matrix1 == [[7, 4, 1],
                       [8, 5, 2],
                       [9, 6, 3]]

    matrix2 = [[5, 1, 9, 11],
               [2, 4, 8, 10],
               [13, 3, 6, 7],
               [15, 14, 12, 16]]
    solution.rotate(matrix2)
    print(matrix2)
    assert matrix2 == [[15, 13, 2, 5],
                       [14, 3, 4, 1],
                       [12, 6, 8, 9],
                       [16, 7, 10, 11]]

    print("所有测试用例通过 ✅")

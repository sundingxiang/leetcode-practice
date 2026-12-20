"""
LeetCode 35. Search Insert Position (搜索插入位置)

给定一个排序数组和一个目标值，在数组中找到目标值，并返回其索引。
如果目标值不存在于数组中，返回它将会被按顺序插入的位置。

请必须使用时间复杂度为 O(log n) 的算法。

示例 1:
    输入: nums = [1, 3, 5, 6], target = 5
    输出: 2

示例 2:
    输入: nums = [1, 3, 5, 6], target = 2
    输出: 1

示例 3:
    输入: nums = [1, 3, 5, 6], target = 7
    输出: 4

约束:
    - 1 <= nums.length <= 10^4
    - -10^4 <= nums[i] <= 10^4
    - nums 为无重复元素的升序排列数组
    - -10^4 <= target <= 10^4
"""

from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        """
        二分查找：找「第一个 >= target」的位置，即左边界。

        思路:
            - 用二分不断缩小范围。
            - 若 nums[mid] < target，说明目标在右半边，left 右移。
            - 否则（nums[mid] >= target），目标在左半边（含 mid），right 左移。
            - 循环结束时，left 正好指向「第一个 >= target」的位置：
                * 若 target 存在，left 就是它的下标；
                * 若不存在，left 就是它应该插入的位置。

        时间复杂度: O(log n)
        空间复杂度: O(1)
        """
        left, right = 0, len(nums) - 1
        # 二分法 while 用 <=，不是 <
        while left <= right:
            # 取 mid 的固定写法，避免 (left + right) 溢出
            mid = left + (right - left) // 2
            if nums[mid] < target:
                left = mid + 1  # 目标在右半边
            else:
                right = mid - 1  # 目标在左半边（含 mid）
        # left 就是第一个 >= target 的位置（即 target 的下标或插入位置）
        return left

        # 方法二：直接用 Python 的 bisect 库
        # import bisect
        # return bisect.bisect_left(nums, target)


if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    print(solution.searchInsert([1, 3, 5, 6], 5))
    assert solution.searchInsert([1, 3, 5, 6], 5) == 2

    # 示例 2
    print(solution.searchInsert([1, 3, 5, 6], 2))
    assert solution.searchInsert([1, 3, 5, 6], 2) == 1

    # 示例 3
    print(solution.searchInsert([1, 3, 5, 6], 7))
    assert solution.searchInsert([1, 3, 5, 6], 7) == 4

    # 补充：插到最前面
    print(solution.searchInsert([1, 3, 5, 6], 0))
    assert solution.searchInsert([1, 3, 5, 6], 0) == 0

    print("所有测试用例通过 ✅")

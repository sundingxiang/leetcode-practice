"""
LeetCode 34. Find First and Last Position of Element in Sorted Array
(在排序数组中查找元素的第一个和最后一个位置)

给你一个按照非递减顺序排列的整数数组 nums，和一个目标值 target。
请你找出给定目标值在数组中的开始位置和结束位置。

如果数组中不存在目标值 target，返回 [-1, -1]。

你必须设计并实现时间复杂度为 O(log n) 的算法解决此问题。

示例 1:
    输入: nums = [5, 7, 7, 8, 8, 10], target = 8
    输出: [3, 4]

示例 2:
    输入: nums = [5, 7, 7, 8, 8, 10], target = 6
    输出: [-1, -1]

示例 3:
    输入: nums = [], target = 0
    输出: [-1, -1]

约束:
    - 0 <= nums.length <= 10^5
    - -10^9 <= nums[i] <= 10^9
    - nums 是一个非递减数组
    - -10^9 <= target <= 10^9
"""

from typing import List


class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        """
        用两次二分查找分别定位「第一个」和「最后一个」位置。

        思路:
            - 找第一个位置：不断缩小右边界，找到第一个 >= target 的下标。
            - 找最后一个位置：不断缩小左边界，找到最后一个 <= target 的下标。
            - 若第一个位置 > 最后一个位置，说明 target 不存在，返回 [-1, -1]。

        时间复杂度: O(log n)，两次二分
        空间复杂度: O(1)
        """

        # 找第一个 >= target 的位置（左边界）
        def find_first(nums, target):
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] < target:
                    left = mid + 1  # 目标在右半边
                else:
                    right = mid - 1  # 目标在左半边（含 mid）
            # 循环结束时 left 指向第一个 >= target 的位置
            return left

        # 找最后一个 <= target 的位置（右边界）
        def find_last(nums, target):
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] <= target:
                    left = mid + 1  # 目标在右半边（含 mid）
                else:
                    right = mid - 1  # 目标在左半边
            # 循环结束时 right 指向最后一个 <= target 的位置
            return right

        first = find_first(nums, target)
        last = find_last(nums, target)

        # first > last 说明不存在
        if first <= last:
            return [first, last]
        return [-1, -1]

        # 方法二：直接用 Python 的 bisect 库
        # import bisect
        # left = bisect.bisect_left(nums, target)   # 第一个 >= target 的位置
        # right = bisect.bisect_right(nums, target) - 1  # 最后一个 <= target 的位置
        # if left <= right:
        #     return [left, right]
        # return [-1, -1]

    #sdx
    # # 找第一个
    # def findLeft(self, nums, target):
    #     left = 0
    #     right = len(nums) - 1
    #     # 使用二分法时while后面是 <=,不是<
    #     while left <= right:
    #         # 取mid的固定写法如下，不能写成mid=(right - left) // 2
    #         mid = left + (right - left) // 2
    #         # 数组中间值是target
    #         if nums[mid] == target:
    #             # nums[mid - 1] < target 说明mid就是第一个target的位置，因为数组是有序的
    #             if mid == 0 or nums[mid - 1] < target:
    #                 return mid
    #             # 此分支的情况是 nums[mid - 1] == target，所以要继续往左边找
    #             else:
    #                 right = mid - 1
    #         # 第一个target 在数组右半部
    #         elif nums[mid] < target:
    #             left = mid + 1
    #         # 第一个target 在数组左半部
    #         else:
    #             right = mid - 1
    #     return -1
    #
    # # 找最后一个
    # def findRight(self, nums, target):
    #     left = 0
    #     right = len(nums) - 1
    #     while left <= right:
    #         mid = left + (right - left) // 2
    #         if nums[mid] == target:
    #             if mid == len(nums) - 1 or nums[mid + 1] > target:
    #                 return mid
    #             else:
    #                 left = mid + 1
    #         elif nums[mid] < target:
    #             left = mid + 1
    #         else:
    #             right = mid - 1
    #     return -1
    #
    # def searchRange(self, nums, target):
    #     """
    #     :type nums: List[int]
    #     :type target: int
    #     :rtype: List[int]
    #     """
    #     # 有序数组 + O(log n) --> 二分查找
    #     # 本题目使用两次二分查找 2O(log n) --> O(log n)
    #     return [self.findLeft(nums, target), self.findRight(nums, target)]


if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    print(solution.searchRange([5, 7, 7, 8, 8, 10], 8))
    assert solution.searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]

    # 示例 2
    print(solution.searchRange([5, 7, 7, 8, 8, 10], 6))
    assert solution.searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]

    # 示例 3：空数组
    print(solution.searchRange([], 0))
    assert solution.searchRange([], 0) == [-1, -1]

    # 补充：全部都是 target
    print(solution.searchRange([2, 2, 2], 2))
    assert solution.searchRange([2, 2, 2], 2) == [0, 2]

    print("所有测试用例通过 ✅")

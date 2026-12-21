"""
LeetCode 33. Search in Rotated Sorted Array (搜索旋转排序数组)

整数数组 nums 按升序排列，数组中的值「互不相同」。

在传递给函数之前，nums 在预先未知的某个下标 k（0 <= k < nums.length）上进行了旋转，
使数组变为 [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]（下标从 0 开始计数）。
例如，[0, 1, 2, 4, 5, 6, 7] 在下标 3 处经旋转后可能变为 [4, 5, 6, 7, 0, 1, 2]。

给你旋转后的数组 nums 和一个整数 target，如果 nums 中存在这个目标值 target，则返回它的下标，
否则返回 -1。

你必须设计一个时间复杂度为 O(log n) 的算法解决此问题。

示例 1:
    输入: nums = [4, 5, 6, 7, 0, 1, 2], target = 0
    输出: 4

示例 2:
    输入: nums = [4, 5, 6, 7, 0, 1, 2], target = 3
    输出: -1

示例 3:
    输入: nums = [1], target = 0
    输出: -1

约束:
    - 1 <= nums.length <= 5000
    - -10^4 <= nums[i] <= 10^4
    - nums 中的每个值都独一无二
    - 题目数据保证 nums 在预先未知的某个下标上进行了旋转
    - -10^4 <= target <= 10^4
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        旋转数组的二分查找：每次先判断哪半边是「有序的」。

        思路:
            - 旋转后的数组一分为二，至少有一半是有序的。
            - 取 mid 后，判断左半边是否有序（nums[left] <= nums[mid]）：
                * 左半边有序：若 target 落在 [nums[left], nums[mid]) 内，去左半边找；
                  否则去右半边找。
                * 否则右半边有序：若 target 落在 (nums[mid], nums[right]] 内，去右半边找；
                  否则去左半边找。
            - 通过「有序区间」来判断 target 是否在其中，从而每次舍弃一半。

        时间复杂度: O(log n)
        空间复杂度: O(1)
        """
        left, right = 0, len(nums) - 1
        # 二分法 while 用 <=，不是 <
        while left <= right:
            # 取 mid 的固定写法，避免 (left + right) 溢出
            mid = left + (right - left) // 2
            # 找到目标直接返回
            if nums[mid] == target:
                return mid

            # 情况一：左半边 [left, mid] 是有序的
            # 注意这里必须加等号，不然会漏情况
            if nums[left] <= nums[mid]:
                # target 恰好落在左半边这个有序区间内
                # 因为前面已经单独判断了target==nums[mid]，所以and后面不用加等号
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            # 情况二：右半边 [mid, right] 是有序的
            else:
                # target 恰好落在右半边这个有序区间内
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        # 没找到
        return -1




if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    print(solution.search([4, 5, 6, 7, 0, 1, 2], 0))
    assert solution.search([4, 5, 6, 7, 0, 1, 2], 0) == 4

    # 示例 2
    print(solution.search([4, 5, 6, 7, 0, 1, 2], 3))
    assert solution.search([4, 5, 6, 7, 0, 1, 2], 3) == -1

    # 示例 3
    print(solution.search([1], 0))
    assert solution.search([1], 0) == -1

    # 补充：未旋转（就是普通有序数组）
    print(solution.search([1, 2, 3, 4, 5], 4))
    assert solution.search([1, 2, 3, 4, 5], 4) == 3

    print("所有测试用例通过 ✅")

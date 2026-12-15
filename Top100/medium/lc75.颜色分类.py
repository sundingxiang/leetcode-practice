"""
LeetCode 75. Sort Colors (颜色分类)

给定一个包含红色、白色和蓝色、共 n 个元素的数组 nums，原地对它们进行排序，
使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。

我们使用整数 0、1 和 2 分别表示红色、白色和蓝色。

必须在不使用库内置的 sort 函数的情况下解决这个问题。

示例 1:
    输入: nums = [2, 0, 2, 1, 1, 0]
    输出: [0, 0, 1, 1, 2, 2]

示例 2:
    输入: nums = [2, 0, 1]
    输出: [0, 1, 2]

约束:
    - n == nums.length
    - 1 <= n <= 300
    - nums[i] 为 0、1 或 2
"""

from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        荷兰国旗问题：用「三个指针」一趟扫描完成排序。

        思路:
            - p0 指向「0 的右边界」的下一个位置，其左边全是 0。
            - p2 指向「2 的左边界」的前一个位置，其右边全是 2。
            - i 是当前扫描指针，从左到右走一遍：
                * 遇到 0：与 p0 交换，p0 右移，i 右移。
                * 遇到 2：与 p2 交换，p2 左移（i 不动，因为换过来的数还没检查）。
                * 遇到 1：直接 i 右移。
            - 当 i 越过 p2 时结束。

        时间复杂度: O(n)，只遍历一遍
        空间复杂度: O(1)，原地排序
        """
        # p0：下一个 0 应该放的位置；p2：下一个 2 应该放的位置
        p0 = 0
        p2 = len(nums) - 1
        # 当前扫描位置
        i = 0
        # i 超过 p2 时，右边的 2 已经排好，结束
        while i <= p2:
            if nums[i] == 0:
                # 把 0 换到左边
                nums[i], nums[p0] = nums[p0], nums[i]
                p0 += 1
                i += 1
            elif nums[i] == 2:
                # 把 2 换到右边；换过来的元素还没看，所以 i 不动
                nums[i], nums[p2] = nums[p2], nums[i]
                p2 -= 1
            else:
                # 1 已经在正确位置，跳过
                i += 1

        # 方法二：计数排序（两次遍历，时间 O(n)，空间 O(1)）
        # 先数出 0、1、2 的个数，再按顺序重写数组
        # count0 = nums.count(0)
        # count1 = nums.count(1)
        # for i in range(count0):
        #     nums[i] = 0
        # for i in range(count0, count0 + count1):
        #     nums[i] = 1
        # for i in range(count0 + count1, len(nums)):
        #     nums[i] = 2

        #方法二的另一种写法
        # 思考：原地-》空间复杂度为O(1):O(1)不是说完全不申请空间，而是可以申请长度为常数的空间
        # 计数器排序
        count = [0] * 3
        for i in nums:
            count[i] += 1
        # count:[2,2,2]
        curr = 0
        for i, c in enumerate(count):
            for j in range(c):
                nums[curr] = i
                curr += 1


if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    nums1 = [2, 0, 2, 1, 1, 0]
    solution.sortColors(nums1)
    print(nums1)
    assert nums1 == [0, 0, 1, 1, 2, 2]

    # 示例 2
    nums2 = [2, 0, 1]
    solution.sortColors(nums2)
    print(nums2)
    assert nums2 == [0, 1, 2]

    # 补充：单个元素
    nums3 = [1]
    solution.sortColors(nums3)
    print(nums3)
    assert nums3 == [1]

    print("所有测试用例通过 ✅")

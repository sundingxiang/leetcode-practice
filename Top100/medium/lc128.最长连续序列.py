"""
LeetCode 128. Longest Consecutive Sequence (最长连续序列)

给定一个未排序的整数数组 nums，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。

请你设计并实现时间复杂度为 O(n) 的算法解决此问题。

示例 1:
    输入: nums = [100, 4, 200, 1, 3, 2]
    输出: 4
    解释: 最长数字连续序列是 [1, 2, 3, 4]，长度为 4

示例 2:
    输入: nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    输出: 9

约束:
    - 0 <= nums.length <= 10^5
    - -10^9 <= nums[i] <= 10^9
"""

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        用哈希集合，只从「序列起点」开始向后扩展。

        思路:
            - 把所有数字放进集合，去重并支持 O(1) 查找。
            - 只有当一个数的前驱 num-1「不存在」时，它才是某个连续序列的起点。
            - 从每个起点开始，用 while 不断检查 num+1、num+2... 是否在集合里，统计长度。
            - 由于每个数字只会作为「起点」被遍历一次，总复杂度仍是 O(n)。

        时间复杂度: O(n)，每个数字最多被访问常数次
        空间复杂度: O(n)，哈希集合
        """
        # 去重并支持 O(1) 查找
        num_set = set(nums)
        # 记录最长长度
        longest = 0

        for num in num_set:
            # 只从「序列起点」开始统计：num-1 不在集合里，说明 num 是起点
            if num - 1 not in num_set:
                cur = num
                cur_len = 1
                # 不断向后找连续的数字
                while cur + 1 in num_set:
                    cur += 1
                    cur_len += 1
                # 更新最长长度
                longest = max(longest, cur_len)

        return longest


# sdx：方法和上面一样，只是加了详细的注释

# def longestConsecutive(self, nums):
#     # 满足O(n)的方法：哈希查找
#     num_set = set(nums)  # 注意python把数组转化为hashset的写法
#     res = 1
#     # 这个边界不加的话，空数组的用例过不去
#     if len(nums) < 2:
#         return len(nums)
#     for num in num_set:
#         if num - 1 in num_set:  # 说明这个数已经在计算它前面数时计算过了
#             continue
#         curr = num
#         curr_count = 1
#         # 注意：while后面是 curr+1，不能写成 num+1，否则会死循环
#         while curr + 1 in num_set:  # 只要 n+1 存在，就连续统计
#             curr += 1
#             curr_count += 1
#         res = max(res, curr_count) # 更新最大长度
#     return res


if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    print(solution.longestConsecutive([100, 4, 200, 1, 3, 2]))
    assert solution.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4

    # 示例 2
    print(solution.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))
    assert solution.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9

    # 补充：空数组
    print(solution.longestConsecutive([]))
    assert solution.longestConsecutive([]) == 0

    # 补充：单个元素
    print(solution.longestConsecutive([5]))
    assert solution.longestConsecutive([5]) == 1

    print("所有测试用例通过 ✅")

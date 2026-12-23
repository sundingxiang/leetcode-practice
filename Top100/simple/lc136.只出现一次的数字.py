"""
LeetCode 136. Single Number (只出现一次的数字)

给你一个「非空」整数数组 nums，除了某个元素只出现一次以外，其余每个元素均出现两次。
找出那个只出现了一次的元素。

你必须设计并实现线性时间复杂度的算法来解决此问题，且该算法只使用常量额外空间。

示例 1:
    输入: nums = [2, 2, 1]
    输出: 1

示例 2:
    输入: nums = [4, 1, 2, 1, 2]
    输出: 4

示例 3:
    输入: nums = [1]
    输出: 1

约束:
    - 1 <= nums.length <= 3 * 10^4
    - -3 * 10^4 <= nums[i] <= 3 * 10^4
    - 除了某个元素只出现一次以外，其余每个元素均出现两次
"""

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """
        利用「异或」运算的性质：

            - a ^ a = 0（相同数字异或为 0）
            - a ^ 0 = a（任何数与 0 异或还是它本身）
            - 异或满足交换律和结合律

        思路:
            - 把数组里所有数字依次异或起来。
            - 出现两次的数字两两抵消为 0，最后剩下的就是只出现一次的那个数字。

        时间复杂度: O(n)，遍历一遍数组
        空间复杂度: O(1)，只用一个变量
        """
        # 结果变量，初始化为 0（0 与任何数异或不变）
        result = 0
        # 逐个异或，成对的数字会互相抵消
        for num in nums:
            result ^= num
        return result

        #利用map（时间空间都是O(n)）————hashmap 也属于哈希查找。哈希：hastset、hashmap。
        # dist = {}
        # for i in nums:
        #     dist[i] = dist.get(i, 0) + 1
        # for k, v in dist.items():
        #     if v == 1:
        #         return k


if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    print(solution.singleNumber([2, 2, 1]))
    assert solution.singleNumber([2, 2, 1]) == 1

    # 示例 2
    print(solution.singleNumber([4, 1, 2, 1, 2]))
    assert solution.singleNumber([4, 1, 2, 1, 2]) == 4

    # 示例 3
    print(solution.singleNumber([1]))
    assert solution.singleNumber([1]) == 1

    print("所有测试用例通过 ✅")

"""
LeetCode 56. Merge Intervals (合并区间)

以数组 intervals 表示若干个区间的集合，其中单个区间为 intervals[i] = [starti, endi]。
请你合并所有重叠的区间，并返回一个不重叠的区间数组，该数组需恰好覆盖输入中的所有区间。

示例 1:
    输入: intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    输出: [[1, 6], [8, 10], [15, 18]]
    解释: 区间 [1, 3] 和 [2, 6] 重叠，将它们合并为 [1, 6]

示例 2:
    输入: intervals = [[1, 4], [4, 5]]
    输出: [[1, 5]]
    解释: 区间 [1, 4] 和 [4, 5] 可被视为重叠区间

约束:
    - 1 <= intervals.length <= 10^4
    - intervals[i].length == 2
    - 0 <= starti <= endi <= 10^4
"""

from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        先按区间起点排序，再线性合并。

        思路:
            - 按 start 升序排序后，能合并的区间一定连续相邻。
            - 维护结果列表 result：
                * 如果当前区间起点 > 上一个区间终点，说明不重叠，直接加入。
                * 否则重叠，更新上一个区间的终点为两者终点的较大值。

        时间复杂度: O(n log n)，主要花在排序上，合并是 O(n)
        空间复杂度: O(n)，结果数组所需空间
        """
        # 按区间起点排序（in-place）
        intervals.sort(key=lambda x: x[0])

        # 结果列表，先放入第一个区间
        result = [intervals[0]]

        for start, end in intervals[1:]:
            # 取结果中最后一个区间的终点
            last_end = result[-1][1]
            if start <= last_end:
                # 重叠：合并，终点取较大值
                result[-1][1] = max(last_end, end)
            else:
                # 不重叠：直接作为一个新区间
                result.append([start, end])

        return result

    #自己实现：思路与上面一样，只是上面写法更简洁
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # 思路：先按各子区间的起点排序，然后再统计重合。 学会这种按起点排序的写法
        # 重合的判定：前一个区间的end >= 后一个区间的start

        # 1.按照起点排序
        intervals.sort(key=lambda x: x[0])
        # 2.判断是否有重合
        res = []
        for curr in intervals:
            if len(res) == 0:
                res.append(curr)
            # 结果数组中的最后一个
            last_res = res[len(res) - 1]
            # 将当前数组的start与结果数组中最后一个数组的end比较
            if curr[0] > last_res[1]:
                res.append(curr)
            else:
                # 有重合，把二者的最大值赋值给结果数组最后一个数组的end
                # 注意：python直接用max比较两数大小
                end = max(curr[1], last_res[1])
                res[-1][1] = end
        return res




if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    intervals1 = [[1, 3], [2, 6], [8, 10], [15, 18]]
    print(solution.merge(intervals1))
    assert solution.merge(intervals1) == [[1, 6], [8, 10], [15, 18]]

    # 示例 2
    intervals2 = [[1, 4], [4, 5]]
    print(solution.merge(intervals2))
    assert solution.merge(intervals2) == [[1, 5]]

    # 补充：乱序输入 + 完全包含的情况
    intervals3 = [[1, 4], [0, 2], [3, 5]]
    print(solution.merge(intervals3))
    assert solution.merge(intervals3) == [[0, 5]]

    print("所有测试用例通过 ✅")

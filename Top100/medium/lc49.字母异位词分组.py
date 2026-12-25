"""
LeetCode 49. Group Anagrams (字母异位词分组)

给你一个字符串数组，请你将「字母异位词」组合在一起。可以按任意顺序返回结果列表。

字母异位词：由重新排列源单词的所有字母得到的一个新单词（每个字母都使用且只用一次）。

示例 1:
    输入: strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    输出: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]

示例 2:
    输入: strs = [""]
    输出: [[""]]

示例 3:
    输入: strs = ["a"]
    输出: [["a"]]

约束:
    - 1 <= strs.length <= 10^4
    - 0 <= strs[i].length <= 100
    - strs[i] 仅包含小写字母
"""

from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        用「排序后的字符串」作为哈希表的 key，异位词会得到相同的 key。

        思路:
            - 互为异位词的字符串，把它们排序后得到的是同一个字符串。
            - 以排序结果为 key，把原字符串都归到同一个分组里。
            - 最后返回所有分组即可。

            sdx:
            #思路：
                #1.将原数组中的每个字符串按字母序排序；
                #2.将有序词作为key，将排序后一样的所有字符串放到数组中作为value。
                #3.将map的value放到数组中返回

        时间复杂度: O(n * k log k)，n 是字符串个数，k 是字符串平均长度（排序开销）
        空间复杂度: O(n * k)，哈希表存储所有字符串
        """
        # 默认值为 list 的字典，省去手动判断 key 是否存在
        groups = defaultdict(list)

        for s in strs:
            # 排序后作为 key（例如 "eat" -> "aet"）
            key = ''.join(sorted(s))
            groups[key].append(s)

        # 返回所有分组（list(groups.values()) 即可，顺序无关）
        return list(groups.values())

        # 方法二：用「字母计数」作为 key，时间更优 O(n * k)
        # groups = defaultdict(list)
        # for s in strs:
        #     # 长度为 26 的计数数组，转成元组作为 key
        #     count = [0] * 26
        #     for ch in s:
        #         count[ord(ch) - ord('a')] += 1
        #     groups[tuple(count)].append(s)
        # return list(groups.values())

        #方法二的通俗写法
        # tmp = {}
        # for i, str in enumerate(strs):
        #     # base = "".join(sorted(str))
        #     count = [0] * 26
        #     for char in str:
        #         count[ord(char) - ord('a')] += 1
        #     count = tuple(count)
        #     if count not in tmp:
        #         tmp[count] = [str]
        #     else:
        #         tmp[count].append(str)
        # return list(tmp.values())

#=====================================================================================
    #小结：
    #1.字符串内部排序的写法："".join(sorted(str))
    #2.计算字母的字典序的写法：count[ord(char) - ord('a')]
    #3.dist取出所有values放到数组中的写法：list(tmp.values())

#=====================================================================================


if __name__ == "__main__":
    solution = Solution()

    # 示例 1
    result1 = solution.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    print(result1)
    # 顺序无关，比较前先各自排序
    assert sorted(map(sorted, result1)) == sorted(map(sorted, [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]))

    # 示例 2
    result2 = solution.groupAnagrams([""])
    print(result2)
    assert result2 == [[""]]

    # 示例 3
    result3 = solution.groupAnagrams(["a"])
    print(result3)
    assert result3 == [["a"]]

    print("所有测试用例通过 ✅")

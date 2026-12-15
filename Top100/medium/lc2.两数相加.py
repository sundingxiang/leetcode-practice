"""
LeetCode 2. Add Two Numbers (两数相加)

给你两个「非空」的链表，表示两个非负的整数。它们每位数字都是按照「逆序」的方式存储的，
并且每个节点只能存储「一位」数字。

请你将两个数相加，并以相同形式返回一个表示和的链表。

你可以假设除了数字 0 之外，这两个数都不会以 0 开头。

示例 1:
    输入: l1 = [2, 4, 3], l2 = [5, 6, 4]
    输出: [7, 0, 8]
    解释: 342 + 465 = 807

示例 2:
    输入: l1 = [0], l2 = [0]
    输出: [0]

示例 3:
    输入: l1 = [9, 9, 9, 9, 9, 9, 9], l2 = [9, 9, 9, 9]
    输出: [8, 9, 9, 9, 0, 0, 0, 1]

约束:
    - 每个链表中的节点数在范围 [1, 100] 内
    - 0 <= Node.val <= 9
    - 题目数据保证列表表示的数字不含前导零
"""

from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """
        模拟「竖式加法」：从头（个位）开始，逐位相加并处理进位。

        思路:
            - 用虚拟头节点 dummy 简化链表构建。
            - 用 carry 记录进位，每次把 l1.val + l2.val + carry 加起来。
            - 当前位 = 和 % 10，进位 = 和 // 10。
            - 两条链表长度可能不同，短的那条走完后视为 0。
            - 最后如果 carry 仍为 1，需要额外补一个节点。

        时间复杂度: O(max(m, n))，其中 m、n 分别为两条链表的长度
        空间复杂度: O(1)（不计返回结果链表所占空间）

        sdx注意：
        【1】%是整除， // 是取余


        """
        # dummy:哑节点；curry：指针，表示当前节点
        dummy = ListNode(0)
        curr = dummy  # 最开始将指针指向这个哑节点
        # 进位
        carry = 0
        # 只要一个数还有未参加运算的数字，就不结束
        while l1 or l2:
            # 拿到两个节点的节点的值，为空则赋值为0
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0
            sum = x + y + carry
            curr.next = ListNode(sum % 10)  # 赋值两数之和的最后一位
            curr = curr.next  # 指针右移
            carry = sum // 10  # 余数作为进位
            if l1: l1 = l1.next
            if l2: l2 = l2.next
        # 如果两个数字都遍历完了还有进位，就把进位作为最高位
        if carry:
            curr.next = ListNode(carry)
        return dummy.next


def build_list(nums: list) -> Optional[ListNode]:
    """根据列表构建链表，方便测试。"""
    dummy = ListNode(0)
    cur = dummy
    for num in nums:
        cur.next = ListNode(num)
        cur = cur.next
    return dummy.next


def list_to_list(head: Optional[ListNode]) -> list:
    """把链表转回列表，方便断言比较。"""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    solution = Solution()

    # 示例 1: 342 + 465 = 807
    l1 = build_list([2, 4, 3])
    l2 = build_list([5, 6, 4])
    result1 = solution.addTwoNumbers(l1, l2)
    print(list_to_list(result1))
    assert list_to_list(result1) == [7, 0, 8]

    # 示例 2: 0 + 0 = 0
    l1 = build_list([0])
    l2 = build_list([0])
    result2 = solution.addTwoNumbers(l1, l2)
    print(list_to_list(result2))
    assert list_to_list(result2) == [0]

    # 示例 3: 9999999 + 9999 = 10009998
    l1 = build_list([9, 9, 9, 9, 9, 9, 9])
    l2 = build_list([9, 9, 9, 9])
    result3 = solution.addTwoNumbers(l1, l2)
    print(list_to_list(result3))
    assert list_to_list(result3) == [8, 9, 9, 9, 0, 0, 0, 1]

    print("所有测试用例通过 ✅")

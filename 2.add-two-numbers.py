#
# @lc app=leetcode id=2 lang=python3
#
# [2] Add Two Numbers
#
# https://leetcode.com/problems/add-two-numbers/description/
#
# algorithms
# Medium (48.40%)
# Likes:    36892
# Dislikes: 7269
# Total Accepted:    7.1M
# Total Submissions: 14.6M
# Testcase Example:  '[2,4,3]\n[5,6,4]'
#
# You are given two non-empty linked lists representing two non-negative
# integers. The digits are stored in reverse order, and each of their nodes
# contains a single digit. Add the two numbers and return the sum as a linked
# list.
#
# You may assume the two numbers do not contain any leading zero, except the
# number 0 itself.
#
#
# Example 1:
#
#
# Input: l1 = [2,4,3], l2 = [5,6,4]
# Output: [7,0,8]
# Explanation: 342 + 465 = 807.
#
#
# Example 2:
#
#
# Input: l1 = [0], l2 = [0]
# Output: [0]
#
#
# Example 3:
#
#
# Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
# Output: [8,9,9,9,0,0,0,1]
#
#
#
# Constraints:
#
#
# The number of nodes in each linked list is in the range [1, 100].
# 0 <= Node.val <= 9
# It is guaranteed that the list represents a number that does not have leading
# zeros.
#
#
#


# @lc code=start
# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        i = 0
        val = l1.val + l2.val
        carry = val // 10
        rem = val % 10
        l3 = ListNode(rem)
        l4 = l1.next
        l5 = l2.next
        l6 = l3
        while True:
            if l4 == None and l5 == None:
                if carry > 0:
                    l3.next = ListNode(carry)
                return l6
            if l4 == None:
                val = l5.val
                l5 = l5.next
            elif l5 == None:
                val = l4.val
                l4 = l4.next
            else:
                val = l4.val + l5.val
                l4 = l4.next
                l5 = l5.next

            val += carry
            carry = val // 10
            rem = val % 10

            l3.next = ListNode(rem)
            l3 = l3.next


# @lc code=end

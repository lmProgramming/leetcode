#
# @lc app=leetcode id=7 lang=python3
#
# [7] Reverse Integer
#
# https://leetcode.com/problems/reverse-integer/description/
#
# algorithms
# Medium (31.85%)
# Likes:    15620
# Dislikes: 14012
# Total Accepted:    5.1M
# Total Submissions: 15.8M
# Testcase Example:  '123'
#
# Given a signed 32-bit integer x, return x with its digits reversed. If
# reversing x causes the value to go outside the signed 32-bit integer range
# [-2^31, 2^31 - 1], then return 0.
#
# Assume the environment does not allow you to store 64-bit integers (signed or
# unsigned).
#
#
# Example 1:
#
#
# Input: x = 123
# Output: 321
#
#
# Example 2:
#
#
# Input: x = -123
# Output: -321
#
#
# Example 3:
#
#
# Input: x = 120
# Output: 21
#
#
#
# Constraints:
#
#
# -2^31 <= x <= 2^31 - 1
#
#
#


# @lc code=start
class Solution:
    def reverse(self, x: int) -> int:
        max_num_1_power_smaller = (2**31 - 1) // 10
        max_num = 2**31 - 1

        num = 0

        sign = 1 if x >= 0 else -1

        x = abs(x)

        while x != 0:
            last_digit: int = x % 10

            num_temp: int = num
            num_temp += last_digit

            num *= 10
            num += last_digit

            if num >= max_num:
                return 0

            x = x // 10

        return sign * num


# @lc code=end

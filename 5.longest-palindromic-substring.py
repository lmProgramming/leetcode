#
# @lc app=leetcode id=5 lang=python3
#
# [5] Longest Palindromic Substring
#
# https://leetcode.com/problems/longest-palindromic-substring/description/
#
# algorithms
# Medium (37.77%)
# Likes:    32745
# Dislikes: 2015
# Total Accepted:    4.8M
# Total Submissions: 12.6M
# Testcase Example:  '"babad"'
#
# Given a string s, return the longest palindromic substring in s.
#
#
# Example 1:
#
#
# Input: s = "babad"
# Output: "bab"
# Explanation: "aba" is also a valid answer.
#
#
# Example 2:
#
#
# Input: s = "cbbd"
# Output: "bb"
#
#
#
# Constraints:
#
#
# 1 <= s.length <= 1000
# s consist of only digits and English letters.
#
#
#


# @lc code=start
class Solution:
    def isPalindrome(self, s: str, start_index: int, length: int) -> bool:
        end_index: int = start_index + length - 1
        for i in range(length // 2):
            if s[start_index + i] != s[end_index - i]:
                return False
        return True

    def longestPalindrome(self, s: str) -> str:
        total_length = len(s)
        for cur_length in range(total_length, 0, -1):
            for x in range(0, total_length, 1):
                if x + cur_length > total_length:
                    break
                if self.isPalindrome(s, x, cur_length):
                    return s[x : x + cur_length]

        raise ValueError("s must be longer than 1")


# @lc code=end

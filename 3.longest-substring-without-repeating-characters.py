#
# @lc app=leetcode id=3 lang=python3
#
# [3] Longest Substring Without Repeating Characters
#
# https://leetcode.com/problems/longest-substring-without-repeating-characters/description/
#
# algorithms
# Medium (38.98%)
# Likes:    45177
# Dislikes: 2221
# Total Accepted:    9.6M
# Total Submissions: 24.5M
# Testcase Example:  '"abcabcbb"'
#
# Given a string s, find the length of the longest substring without duplicate
# characters.
#
#
# Example 1:
#
#
# Input: s = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3. Note that "bca" and
# "cab" are also correct answers.
#
#
# Example 2:
#
#
# Input: s = "bbbbb"
# Output: 1
# Explanation: The answer is "b", with the length of 1.
#
#
# Example 3:
#
#
# Input: s = "pwwkew"
# Output: 3
# Explanation: The answer is "wke", with the length of 3.
# Notice that the answer must be a substring, "pwke" is a subsequence and not a
# substring.
#
#
#
# Constraints:
#
#
# 0 <= s.length <= 5 * 10^4
# s consists of English letters, digits, symbols and spaces.
#
#
#


# @lc code=start
class Solution(object):
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        curs: list[str] = [s[0]]

        curletters: set[str] = set(s[0])

        longest: int = 1
        curl = 1

        for can in s:
            if can in curletters:
                while True:
                    cand: str = curs[0]
                    curs.pop(0)
                    curletters.discard(cand)
                    curl -= 1
                    if cand == can:
                        break
            curl += 1
            curs += [can]
            curletters.add(can)
            longest = max(longest, curl)

        return longest


# @lc code=end

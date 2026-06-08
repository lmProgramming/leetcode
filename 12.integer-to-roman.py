#
# @lc app=leetcode id=12 lang=python3
#
# [12] Integer to Roman
#
# https://leetcode.com/problems/integer-to-roman/description/
#
# algorithms
# Medium (70.90%)
# Likes:    8597
# Dislikes: 5725
# Total Accepted:    2.2M
# Total Submissions: 3.1M
# Testcase Example:  '3749'
#
# Seven different symbols represent Roman numerals with the following
# values:
#
#
#
#
# Symbol
# Value
#
#
#
#
# I
# 1
#
#
# V
# 5
#
#
# X
# 10
#
#
# L
# 50
#
#
# C
# 100
#
#
# D
# 500
#
#
# M
# 1000
#
#
#
#
# Roman numerals are formed by appending the conversions of decimal place
# values from highest to lowest. Converting a decimal place value into a Roman
# numeral has the following rules:
#
#
# If the value does not start with 4 or 9, select the symbol of the maximal
# value that can be subtracted from the input, append that symbol to the
# result, subtract its value, and convert the remainder to a Roman numeral.
# If the value starts with 4 or 9 use the subtractive form representing one
# symbol subtracted from the following symbol, for example, 4 is 1 (I) less
# than 5 (V): IV and 9 is 1 (I) less than 10 (X): IX. Only the following
# subtractive forms are used: 4 (IV), 9 (IX), 40 (XL), 90 (XC), 400 (CD) and
# 900 (CM).
# Only powers of 10 (I, X, C, M) can be appended consecutively at most 3 times
# to represent multiples of 10. You cannot append 5 (V), 50 (L), or 500 (D)
# multiple times. If you need to append a symbol 4 times use the subtractive
# form.
#
#
# Given an integer, convert it to a Roman numeral.
#
#
# Example 1:
#
#
# Input: num = 3749
#
# Output: "MMMDCCXLIX"
#
# Explanation:
#
#
# 3000 = MMM as 1000 (M) + 1000 (M) + 1000 (M)
# ⁠700 = DCC as 500 (D) + 100 (C) + 100 (C)
# ⁠ 40 = XL as 10 (X) less of 50 (L)
# ⁠  9 = IX as 1 (I) less of 10 (X)
# Note: 49 is not 1 (I) less of 50 (L) because the conversion is based on
# decimal places
#
#
#
# Example 2:
#
#
# Input: num = 58
#
# Output: "LVIII"
#
# Explanation:
#
#
# 50 = L
# ⁠8 = VIII
#
#
#
# Example 3:
#
#
# Input: num = 1994
#
# Output: "MCMXCIV"
#
# Explanation:
#
#
# 1000 = M
# ⁠900 = CM
# ⁠ 90 = XC
# ⁠  4 = IV
#
#
#
#
# Constraints:
#
#
# 1 <= num <= 3999
#
#
#


# @lc code=start
class Solution:
    dec_to_rom_map: dict[int, str] = {
        1: "I",
        2: "II",
        3: "III",
        4: "IV",
        5: "V",
        6: "VI",
        7: "VII",
        8: "VIII",
        9: "IX",
        0: "",
    }

    power_to_rom_set: dict[int, list[str]] = {
        1: ["I", "V", "X"],
        10: ["X", "L", "C"],
        100: ["C", "D", "M"],
        1000: ["M", "XD", "XDD"],
    }

    def digit_to_roman(self, num: int) -> str:
        # assert 0 <= num <= 9

        return self.dec_to_rom_map[num]

    def power_digit_to_roman(self, num: int, power: int) -> str:
        # assert 0 <= num <= 9
        # assert 1 <= power <= 1000

        d: str = self.digit_to_roman(num)

        roman_set: list[str] = self.power_to_rom_set[power]

        one, five, ten = roman_set[0], roman_set[1], roman_set[2]

        xd: str = d.replace("X", ten).replace("V", five).replace("I", one)

        # print(f"num: {num}, power: {power}, d: {d}, xd: {xd}")

        return xd

    def intToRoman(self, num: int) -> str:
        roman = ""
        for i in range(3, -1, -1):
            power = 10**i
            digit = (num // power) % 10
            roman += self.power_digit_to_roman(digit, power)

        return roman


# @lc code=end

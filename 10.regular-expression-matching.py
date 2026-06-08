#
# @lc app=leetcode id=10 lang=python3
#
# [10] Regular Expression Matching
#


# @lc code=start
from typing import Literal

re_types = Literal["match", ".", "*", ".*"]


class ReSegment:
    def __init__(self, p, type: re_types) -> None:
        self.p = p
        self.type = type


class Regex:
    def __init__(self, p) -> None:
        array: list[ReSegment] = []
        last_chars: str = ""
        for l in p:
            if l == "*":
                if len(last_chars) > 1:
                    array.append(ReSegment(last_chars[1:-1], "match"))
                    last_chars = last_chars[-1]

                if last_chars == ".":
                    array.append(ReSegment(last_chars, ".*"))
                else:
                    array.append(ReSegment(last_chars, "*"))

            elif l == ".":
                array.append(ReSegment(last_chars, "match"))

                last_chars = l

        if last_chars:
            array.append(ReSegment(last_chars, "match"))

        self.arr: list[ReSegment] = array

    def next(self) -> ReSegment:
        return self.arr.pop(0)


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        re: Regex = Regex(p)

        s_copy: str = s

        while s_copy:
            try:
                re_next: ReSegment = re.next()
            except IndexError:
                return False

            has_next: bool = len(s_copy) > 1

            if re_next.type == "*":
                char: str = re_next.p
                i = 0
                while s_copy[i] == char:
                    i += 1

                s_copy = s_copy[i:]
            
            elif re_next.type == ".":
                if has_next:
                    s_copy = s_copy[1:]
                else:
                    return False
            else:
                len_re_segment = len(re_next.p)
                if len(s_copy) >= len_re_segment:
                    if s_copy[0:len_re_segment] != re_next.p:
                        return False
                    s_copy = s_copy[len_re_segment:]

        return True


# @lc code=end

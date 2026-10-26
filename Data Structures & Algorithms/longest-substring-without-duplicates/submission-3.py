class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tot = 0
        map = {}
        l = 0
        for i, r in enumerate(s):
            if r in map:
                l = max(l, map[r] + 1)
            map[r] = i
            tot = max(tot, i - l + 1)
        return tot



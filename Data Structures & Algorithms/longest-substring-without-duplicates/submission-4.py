class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tot = 0
        map = {}
        l = 0
        for r in range(len(s)):
            if s[r] in map:
                l = max(l, map[s[r]] + 1)
            map[s[r]] = r
            tot = max(r - l + 1, tot)
        return tot

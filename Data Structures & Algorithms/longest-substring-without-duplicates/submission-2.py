class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map = {}
        tot = 0
        l = 0
        for r in range(len(s)):
            if s[r] in map:
                l = max(map[s[r]] + 1, l)
            map[s[r]] = r
            tot = max(tot, r - l + 1)
        return tot

            

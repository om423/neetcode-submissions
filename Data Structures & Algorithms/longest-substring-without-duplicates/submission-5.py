class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map = {}
        longest = 0
        l = 0
        for i in range(len(s)):
            if s[i] in map:
                l = map[s[i]] + 1
            else:
                map[s[i]] = i
                longest = max(i - l + 1, longest)
        return longest

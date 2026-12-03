class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashmap = {}
        longest = 0
        l = 0
        for i in range(len(s)):
            if s[i] in hashmap:
                l = max(hashmap[s[i]] + 1, l)
            hashmap[s[i]] = i
            length = i - l + 1
            longest = max(longest, length)
        return longest
            

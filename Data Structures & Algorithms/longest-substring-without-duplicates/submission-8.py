class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashmap = {}
        longest = 0
        l = 0
        for i in range(len(s)):
            if s[i] in hashmap:
                l = max(l, hashmap[s[i]])
            hashmap[s[i]] = i
            length = i - l
            longest = max(longest, length)
        return longest
            

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashSet = set()
        tot = 0
        l = 0
        for r in range(len(s)):
            while s[r] in hashSet:
                hashSet.remove(s[l])
                l += 1
            hashSet.add(s[r])
            tot = max(tot, r - l + 1)
        return tot

            

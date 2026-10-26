class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        tot = 0
        for num in nums:
            len = 0
            if (num - 1) not in numsSet:
                while (num + len) in numsSet:
                    len += 1
                tot = max(tot, len)
        return tot

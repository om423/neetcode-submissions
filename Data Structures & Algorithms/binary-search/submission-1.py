class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)
        while l < r:
            m = l + (r-l)//2
            if target >= nums[m]:
                l = m + 1
            elif target < nums[m]:
                r = m
        if l and nums[l-1] == target:
            return l-1
        else:
            return -1
        
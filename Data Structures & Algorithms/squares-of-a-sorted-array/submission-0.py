class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l, r = 0, len(nums) - 1
        arr = [0] * len(nums)
        i = l
        while l <= r:
            if (nums[l] * nums[l]) > (nums[r] * nums[r]):
                arr[i] = (nums[l] * nums[l])
                l += 1
                i += 1
            else:
                arr[i] = (nums[r] * nums[r])
                r -= 1
                i += 1
        return arr[::-1]
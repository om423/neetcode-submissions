class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        track = {}
        for i in range(len(nums)):
            remain = target - nums[i]
            if remain in track:
                return [track[remain], i]
            else:
                track[nums[i]] = i
        return 0
        
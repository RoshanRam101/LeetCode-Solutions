class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map = {}
        for num in range(len(nums)):
            if target - nums[num] in map:
                return [map[target-nums[num]], num]
            else:
                if nums[num] not in map:
                    map[nums[num]] = num
        
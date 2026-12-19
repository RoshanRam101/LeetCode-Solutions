class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashMap = {}
        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder in hashMap:
                return [i, hashMap[remainder]]
            if nums[i] not in hashMap:
                hashMap[nums[i]] = i



        
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numSet = set(nums)
        maxCount = 0
        for number in numSet:
            if (number-1) not in numSet:
                count = 1
                while (number + 1) in numSet:
                    count+=1
                    number+=1
                if count > maxCount:
                    maxCount = count
        return maxCount
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """
        has to do with prefix products
        1. make a list of prefix product of everything to the left of the index
        2. make another list of prefix product of everything to the right of the index
        """

        left = [1]
        i = 1
        while i < len(nums):
            left.append(left[i-1] * nums[i-1])
            i+=1

        i = len(nums) - 2 
        right = [1]
        while i >= 0:
            right.append(right[-1] * nums[i+1])
            i-=1 
        right = right[::-1]

        returnList = []
        for index in range(len(left)):
            returnList.append(left[index] * right[index])

        return returnList


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """
        has to do with prefix products
        1. make a list of prefix product of everything to the left of the index
        2. make another list of prefix product of everything to the right of the index
        """
        n = len(nums)
        left = [1] * n
        i = 1
        while i < n:
            left[i] = left[i-1] * nums[i-1]
            i+=1

        i = n - 2 
        right = [1] * n
        while i >= 0:
            right[i] = right[i+1] * nums[i+1]
            i-=1 

        returnList = []
        for index in range(len(left)):
            returnList.append(left[index] * right[index])

        return returnList


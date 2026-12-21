class Solution:
    def addDigits(self, num: int) -> int:
        if len(str(abs(num))) == 1:
            return num
            
        ogLen = len(str(abs(num))) #2
        newList = list(str(abs(num))) # ['3', '8']
        totalSum = 0
        while (ogLen > 1):
            for char in newList:
                totalSum += int(char)
            if len(str(abs(totalSum))) == 1:
                return totalSum
            newList = list(str(abs(totalSum)))
            totalSum = 0

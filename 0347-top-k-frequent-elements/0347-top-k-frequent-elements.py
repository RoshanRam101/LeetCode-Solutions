class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        map = dict(Counter(nums))
        sortedMap = dict(sorted(map.items(), key = lambda item: item[1], reverse = True))
        returnList = list(sortedMap.keys())
        return returnList[:k]
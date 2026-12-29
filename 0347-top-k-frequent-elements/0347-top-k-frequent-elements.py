class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        map = dict(Counter(nums))

        sortMap = dict(sorted(map.items(), key = lambda item: item[1], reverse = True))
        finalList = list(sortMap.keys())
        return finalList[:k]

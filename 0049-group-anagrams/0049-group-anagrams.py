class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}
        for word in strs:
            sortWord = sorted(word)
            if str(sortWord) not in map:
                map[str(sortWord)] = [word]
            else:
                map[str(sortWord)].append(word)

        return list(map.values())


        
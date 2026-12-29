class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}
        for word in strs:
            sortWord = "".join(sorted(word))
            if sortWord not in map:
                map[sortWord] = [word]
            else:
                map[sortWord].append(word)

        return list(map.values())


        
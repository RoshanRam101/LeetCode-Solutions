class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        map1 = {}
        for char1 in s:
            if char1 not in map1:
                map1[char1] = 1
            else:
                map1[char1] +=1
        map2 = {}
        for char2 in t:
            if char2 not in map2:
                map2[char2] = 1
            else:
                map2[char2] +=1
        return map1 == map2


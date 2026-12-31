class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        maps = {")": "(", 
               "}": "{",
               "]": "["
              }
        for char in s:
            if len(stack) == 0 and char in maps:
                return False
            if char not in maps:
                stack.append(char)
            else:
                #char is a key in the map
                if len(stack) != 0 and stack[-1] != maps[char]:
                    return False
                else:
                    stack.pop()
        return len(stack) == 0
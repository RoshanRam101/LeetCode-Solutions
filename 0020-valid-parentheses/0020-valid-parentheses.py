class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        maps = {")": "(", 
               "}": "{",
               "]": "["
              }
        for char in s:
            if char not in maps:
                stack.append(char)
            elif not stack or stack[-1] != maps[char]:
                return False
            else:
                stack.pop()
        return len(stack) == 0
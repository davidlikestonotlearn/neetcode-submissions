class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sItems = {}

        if len(s) != len(t):
            return False

        for char in s:
            if char in sItems:
                sItems[char] += 1
            else:
                sItems[char] = 1

        for char in t:
            if char in sItems:
                sItems[char] -= 1
            else:
                return False
            if sItems[char] < 0:
                return False

        return True 
        
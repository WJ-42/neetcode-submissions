class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        countS = {}
        countT = {}
        for letter in s:
            if letter in countS:
                countS[letter] = countS[letter] + 1
            else: countS[letter] = 1
        for letter in t:
            if letter in countT:
                countT[letter] = countT[letter] + 1
            else: countT[letter] = 1
        for c in countS:
            if c not in countT or countS[c] != countT[c]:
                return False
        return True
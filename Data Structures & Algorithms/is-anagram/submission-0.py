# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.
# Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = {}
        for letter in s:
            if letter in counts:
                counts[letter] = counts[letter] + 1
            else: counts[letter] = 1
        for ch in t:
            if ch not in counts or counts[ch] == 0:
                return False
            counts[ch] = counts[ch] - 1
        return True
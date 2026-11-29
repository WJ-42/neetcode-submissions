# what we want, is a function that returns true if any value appears more than
# once in an array, and false if no value appears more than once
from typing import List
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        for n in nums:
            if n in seen:
                return True
            seen.append(n)
        return False
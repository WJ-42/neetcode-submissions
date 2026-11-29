# what we want, is a function that returns true if any value appears more than
# once in an array, and false if no value appears more than once
from typing import Set
from typing import List
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() # this is a list, {} is a dict
        for n in nums: # iterating through the list
            if n in seen: # if this was a dict, the time complexity would be O(1), but since its a list, its O(n), since dict uses key value pairs and lists / arrays 
                return True
            seen.add(n) # if the int is not in seen already, add it to seen.
        return False

# Example 1:

# Input: nums = [1, 2, 3, 3] | it loops through the array and adds them to seen if they are not already present

# Output: true # then terminates when it reaches in this case, index 3 / the second three


# Example 2:

# Input: nums = [1, 2, 3, 4]

# Output: false
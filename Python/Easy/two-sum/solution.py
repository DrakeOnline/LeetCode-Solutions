from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # tracks process numbers
        processed = {}

        # Creates a hash-table where the complement is the key and the index is the value
        for index, num in enumerate(nums):
            # Subtracts current number from target
            complement = target - num


            if complement in processed:
                return [processed[complement], index]
            
            processed[num] = index
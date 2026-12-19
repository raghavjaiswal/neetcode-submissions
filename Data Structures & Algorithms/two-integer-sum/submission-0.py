class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        countT = {}

        for i in range(len(nums)):
            needed = target - nums[i]

            if needed in countT:
                return[countT[needed], i]
            
            countT[nums[i]] = i
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        k = 0
        longest = 0
        for i in range (0, len(nums)):
            if nums [i] == 1:
                k += 1
                longest = max (longest, k)
            else:
                k=0

        return longest
        
    
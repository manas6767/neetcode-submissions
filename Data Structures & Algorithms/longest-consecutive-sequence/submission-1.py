class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        
        # first , we will sort in in ascending order
        nums.sort()

        longest = 0
        count = 1
        for i in range(1, (len(nums))):
            if nums[i] == nums[i - 1] + 1:
                count += 1
            elif nums[i] == nums[i - 1]:
                count = count
            else:
                if count > longest:
                    longest = count
                count = 1
        
        # if longest goes till last no.
            if count > longest:
                longest = count

        return longest

       
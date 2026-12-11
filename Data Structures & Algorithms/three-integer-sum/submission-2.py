class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        for i in range(len(nums) -1):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
             # i > 0 is included beacuse for i = 0 we r checking first no wit last no   and       for a list like [0,0,0] this will creaet problems
            for j in range(i + 1,len(nums)):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                tmp  = 0 - (nums[i] + nums[j])
                l = j + 1
                n = len(nums) - 1
                while l <= n:
                    mid = l + (n - l)//2
                    
                    if nums[i] + nums[j] + nums[mid] == 0:
                        if [nums[i], nums[j], nums[mid]] not in output:
                            output.append([nums[i], nums[j], nums[mid]])
                            break
                    elif nums[i] + nums[j] + nums[mid] < 0:
                        l = mid + 1
                    else:
                        n = mid - 1
        return output
                        

            

        
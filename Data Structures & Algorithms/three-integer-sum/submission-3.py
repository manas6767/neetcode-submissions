class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        count = defaultdict(int)
        
        for num in nums:
            count[num] += 1

        for i in range(len(nums)):
            count[nums[i]] -= 1
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            # i > 0 is beacause for i=0 we will be checking first num with last which will create problem for a list like [0,0,0]

            for j in range(i + 1, len(nums)):
                count[nums[j]] -= 1
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                target = -(nums[i] + nums[j])

                if count[target] > 0:
                    output.append([nums[i], nums[j], target])
            
            for j in range(i + 1, len(nums)):
                count[nums[j]] += 1
        return output
                        

            

        
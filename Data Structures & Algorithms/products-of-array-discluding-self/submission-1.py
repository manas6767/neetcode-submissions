class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prod = 1
        zero_cnt = 0
        for num in nums:
            if num != 0:
                prod = prod * num
            else:
                zero_cnt += 1
                if zero_cnt > 1:
                    return [0] * len(nums)
        
        output = [0]* len(nums)
        for i,c in enumerate(nums):
            if zero_cnt != 0:
                output[i] = 0 if c != 0 else prod
            else:
                output[i] = prod // c
        return output
        

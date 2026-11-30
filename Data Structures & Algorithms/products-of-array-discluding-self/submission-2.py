class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pref = [0] * n  # this will contain product of elemts to the left ofthe curr no. 
        pref[0] = 1  
        suff = [0] * n  # this will contain product of elemts to the right ofthe curr no.     
        suff[-1] = 1  
        res = [0] * n   # result

        for i in range(1, n):
            pref[i] = nums[i - 1] * pref[i - 1]
            # storing the prefix mult for each number at its place

        for i in range(n - 2, -1, -1):
            suff[i] = nums[i + 1] * suff[i + 1]

        for i in range(n):
            res[i] = pref[i] * suff[i]

        return res


   

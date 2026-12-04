class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        for i in range(n):
            tmp = target - numbers[i]
            l = i + 1
            r = n - 1
            while l <= r:
                mid = l + (r - l)//2 # go to the mid each time
                if numbers[mid] == tmp:
                    return [i + 1, mid + 1]        
                elif numbers[mid] < tmp:
                    l = mid + 1
                else:
                    r = mid - 1

        return []
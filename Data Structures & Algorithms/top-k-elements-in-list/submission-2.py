class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for num in nums:
            dic[num] = dic.get(num, 0) + 1
        
        final_list = []
        visited = []
        for i in range(k):
            highest_count = max(count for num, count in dic.items() if num not in visited)
            for num, count in dic.items():
                if count == highest_count and num not in visited:
                    final_list.append(num)
                    visited.append(num)
                    break
        return final_list



        
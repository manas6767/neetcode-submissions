class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for num in nums:
            dic[num] = dic.get(num, 0) + 1
        
        lists = [[] for i in range(len(nums) + 1)]
        # index of list inside lists is the count for a particular number
        # since max no. count can be the size of the original loist

        for num,count in dic.items():
            lists[count].append(num)
        
        final_list = []
        for i in range(len(lists) - 1,0,-1):
            list_ = lists[i]
            for num in list_:
                final_list.append(num)
                if len(final_list) == k:
                    return final_list




        
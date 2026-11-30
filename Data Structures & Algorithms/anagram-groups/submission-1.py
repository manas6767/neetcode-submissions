class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}

        for word in strs:
            count = [0]*26 # List containing 26 zeros, oe for each alphabet
            for alpha in word:
                count[ord(alpha) - ord('a')] += 1 # a to z , 0 to 25

            key = tuple(count) # list/dict cannot be passed as a key in a    
                            # dictionary, tuples can be
            if key not in dic:
                dic[key] = []
            dic[key].append(word)

        return list(dic.values())


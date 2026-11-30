class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        else:
            dicts = {}
            for alpha in s:
                if alpha in dicts:  
                    dicts[alpha] += 1
                else:
                    dicts[alpha] = 1

            dictt = {}
            for beta in t:
                if beta in dictt:  
                    dictt[beta] += 1
                else:
                    dictt[beta] = 1

            if dicts == dictt:
                return True
            else:
                return False

        
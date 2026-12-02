class Solution:
    def isPalindrome(self, s: str) -> bool:
        forward = ""
        for alpha in s:
            if alpha != " " and alpha.isalnum() == True:
                forward += alpha.lower()
        reverse = forward[::-1]
        
        if forward == reverse:
            return True
        else:
            return False
        

        
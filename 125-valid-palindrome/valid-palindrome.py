class Solution:
    def isPalindrome(self, s: str) -> bool:
        d=""
        for i in s:
            if(i.isalnum()):
                d+=i.lower()
        i=0
        j=len(d)-1
        while(i<=j):
            if(d[i]!=d[j]):
                return False
            i+=1
            j-=1
        return True
        
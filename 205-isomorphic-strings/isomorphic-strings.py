class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d={}
        f={}
        if(len(s)!=len(t)):
            return False
        for i in range(len(s)):
            if(s[i] in d and d[s[i]]!=t[i]):
                return False
            if(t[i] in f and f[t[i]]!=s[i]):
                return False
            d[s[i]]=t[i]
            f[t[i]]=s[i]
        return True

        
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d={} 
        l=[]
        for i in range(0,len(strs)):
            key=strs[i]
            key=tuple(sorted(key))
            if key not in d:
                d[key]=[strs[i],]
            else:
                d[key].append(strs[i])
        for i in d:
            l.append(d[i])
        return l

        
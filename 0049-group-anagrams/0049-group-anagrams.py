class Solution(object):
    def groupAnagrams(self, strs):
        result=defaultdict(list)
        for s in strs:
            count=[0]*26
            for c in s:
                count[ord(c)-ord("a")]+=1
            result[tuple(count)].append(s) #we cant add a list as a key in python so we r converting i tto tuple since it is immutable
        return list(result.values())
        
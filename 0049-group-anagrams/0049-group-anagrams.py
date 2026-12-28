class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hash_map=defaultdict(list)
        
        for i in strs:
            count=[0]*26
            for ch in i:
                count[ord(ch)-ord("a")]+=1
            hash_map[tuple(count)].append(i)
        return list(hash_map.values())


        
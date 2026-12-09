class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #Solution 1
      
        #Soulution 2:

        from collections import defaultdict

        d=defaultdict(list)
        for i in strs:
            chars=[0]*26
            for ch in i:
                chars[ord(ch)-ord('a')]+=1
            key=tuple(chars)
            d[key].append(i)
        return list(d.values())







        
        
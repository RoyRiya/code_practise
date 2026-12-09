class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
      #Solution 1
        output=[] #list of list
        count=0
        dic={}
        for i in strs:
            sorted_i=''.join(sorted(i))
            if sorted_i in dic:
                output[dic[sorted_i]].append(i)
            else:
                dic[sorted_i]=count
                output.append([i])
                count+=1
        return output
    

        
        
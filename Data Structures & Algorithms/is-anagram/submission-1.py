class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==len(t):
            char_dic={}
            for i in s:
                if i in char_dic:
                    char_dic[i]+=1
                else:
                    char_dic[i]=1
            for j in t:
                if j in char_dic:
                    char_dic[j]-=1
                else:
                    return False
            for key in char_dic.keys():
                if char_dic[key]!=0:
                    return False
            return True
            
        else:
            return False
        
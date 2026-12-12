class Solution:

    def encode(self, strs: List[str]) -> str:

        s=''
        for i in strs:
            a=str(len(i))
            s+=a+'#'+i
        return s

    def decode(self, s: str) -> List[str]:
        word=''
        output=[]
        l=len(s)
        #print(s)
        c=0
        while(c<l):
            sub_word_len=''
            while s[c]!='#':
                sub_word_len+=s[c]
                c+=1
            a=int(sub_word_len)
            word=s[c+1:c+a+1]
            output.append(word)
            c=c+a+1
        return output



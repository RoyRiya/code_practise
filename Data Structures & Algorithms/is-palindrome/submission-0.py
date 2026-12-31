class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''.join(c for c in s if c.isalnum())
        clean=clean.lower()
        L=0
        R=len(clean)-1
        while(L<R):
            if clean[L]==clean[R]:
                L+=1
                R-=1
            else:
                return False
        return True

        
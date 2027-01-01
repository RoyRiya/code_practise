class TimeMap:

    def __init__(self):
        self.store={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.store:
            self.store[key].append((value,timestamp))
        else:
            self.store[key]=[(value,timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        temp=self.store[key]
        L=0
        n=len(temp)
        R=n-1
        if L==R:
            if temp[0][1]<=timestamp:
                return temp[0][0]
            else:
                return ""
        while(L<=R):
            mid=(L+R)//2
            if temp[mid][1]>timestamp:
                R=mid-1
            else:
                if temp[mid][1]==timestamp:
                    return temp[mid][0]
                else:
                    L=mid+1

        if L>R:
            if L-1<n and temp[L-1][1]<=timestamp:
                return temp[L-1][0]
        
        return ""
                

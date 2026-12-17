class Pair:
    def __init__(self,key,value):
        self.key=key
        self.value=value

class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity=capacity
        self.map=[None]*capacity
        self.size=0

    def hash_key(self,key):
        index=key%self.capacity
        return index

    def insert(self, key: int, value: int) -> None:
        index=self.hash_key(key)
        while True:
            if self.map[index]==None:
                self.map[index]=Pair(key,value)
                self.size=self.size+1
                if self.size>=self.capacity//2:
                    self.resize()
                return
            elif self.map[index].key==key:
                self.map[index].value=value
                return
            else:
                index=index+1
                index=index % self.capacity
             
    def get(self, key: int) -> int:
        index=self.hash_key(key)
        while(self.map[index]!=None):
            if self.map[index].key==key:
                return self.map[index].value
            else:
                index=index+1
                index= index % self.capacity
        return -1

    def remove(self, key: int) -> bool:
        index=self.hash_key(key)
        while(self.map[index]!=None):
            if self.map[index].key==key:
                self.map[index]=None
                self.size=self.size-1
                return True
            else:
                index=index+1
                index=index % self.capacity
        return False

    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        self.capacity=self.capacity*2
        newmap=[None]*self.capacity
        oldmap=self.map
        self.map=newmap
        self.size=0
        for pair in oldmap:
            if pair:
                self.insert(pair.key,pair.value)



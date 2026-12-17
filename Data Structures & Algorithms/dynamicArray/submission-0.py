class DynamicArray:
    
    def __init__(self, capacity: int):
        if capacity>0:
            self.capacity=capacity
        self.length=0
        self.arr=[0]*capacity


    def get(self, i: int) -> int:
        if i<self.length:
            return self.arr[i]


    def set(self, i: int, n: int) -> None:
        self.arr[i]=n


    def pushback(self, n: int) -> None:
        if self.length==self.capacity:
            self.resize()
        self.arr[self.length]=n
        self.length=self.length+1


    def popback(self) -> int:
        self.length=self.length-1
        return self.arr[self.length]
 

    def resize(self) -> None:
        self.capacity=2*self.capacity
        newarr=[0]*self.capacity

        for i in range(self.length):
            newarr[i]=self.arr[i]
        self.arr=newarr
            


    def getSize(self) -> int:
        return self.length
        
    
    def getCapacity(self) -> int:
        return self.capacity
        

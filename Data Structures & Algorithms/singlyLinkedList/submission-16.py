
class LinkNode:
    def __init__(self,val):
        self.next=None
        self.val=val


class LinkedList:
    
    def __init__(self):
        self.head=LinkNode(-1)
        self.tail=self.head
    
    def get(self, index: int) -> int:
        curr=self.head.next
        i=0
        while(curr):
            if i==index:
                return curr.val
            else:
                i=i+1
                curr=curr.next
        return -1
        

    def insertHead(self, val: int) -> None:
        temp=LinkNode(val)
        temp.next=self.head.next
        self.head.next=temp
        if not temp.next:
            self.tail=temp
        
        

    def insertTail(self, val: int) -> None:
        temp=LinkNode(val)
        self.tail.next=temp
        self.tail=temp

    def remove(self, index: int) -> bool:
        curr=self.head.next
        if not curr:
            return False
        elif curr and (not curr.next):
            if index>0:
                return False
            else:
                self.tail=self.head
                self.head.next=None
                return True
        else:
            i=0
            while(i<index and curr):
                if i+1==index:
                    break
                curr=curr.next
                i=i+1
            if i+1==index or index==0:
                if index==0:
                    self.head.next=curr.next
                else:
                    curr.next=curr.next.next
                if not curr.next:
                    self.tail=curr
                return True
            else:
                return False

        

    def getValues(self) -> List[int]:
        curr=self.head.next
        array=[]
        while(curr):
            array.append(curr.val)
            curr=curr.next
        return array
        

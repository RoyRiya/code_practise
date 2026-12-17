class LinkNode:
    def __init__(self,value):
        self.val=value
        self.next=None
        self.prev=None

class Deque:
    
    def __init__(self):
        self.head=LinkNode(-1)
        self.tail=LinkNode(-1)
        self.head.next=self.tail
        self.tail.prev=self.head


    def isEmpty(self) -> bool:
        curr=self.head.next
        if curr==self.tail:
            return True
        else:
            return False

    def append(self, value: int) -> None:
        newnode=LinkNode(value)
        if self.isEmpty():
            newnode.prev=self.head
            newnode.next=self.tail
            self.head.next=newnode
            self.tail.prev=newnode
        else:
            newnode.prev=self.tail.prev
            newnode.next=self.tail
            self.tail.prev.next=newnode
            self.tail.prev=newnode
            

    def appendleft(self, value: int) -> None:
        newnode=LinkNode(value)
        if self.isEmpty():
            newnode.prev=self.head
            newnode.next=self.tail
            self.head.next=newnode
            self.tail.prev=newnode
        else:
            newnode.prev=self.head
            newnode.next=self.head.next
            self.head.next.prev=newnode
            self.head.next=newnode
        

    def pop(self) -> int:
        curr=self.tail.prev
        if self.isEmpty():
            return -1
        else:
            a=curr.val
            curr.prev.next=self.tail
            self.tail.prev=curr.prev
            return a

    def popleft(self) -> int:
        curr=self.head.next
        if self.isEmpty():
            return -1
        else:
            val=curr.val
            self.head.next=curr.next
            curr.next.prev=self.head
            return val
        

class LinkNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.prev = prev
        self.next = next

# For double-linked lists
class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, index: int) -> int:
        if self.head is not None:
            curr = self.head
            i = 0
            while curr is not None:
                if i == index: return curr.val
                curr = curr.next
                i += 1
        return -1

    def addAtHead(self, val: int) -> None:
        if self.head is not None:
            temp = self.head
            self.head = LinkNode(val, self.head)
            temp.prev = self.head
        else:
            self.tail = self.head = LinkNode(val)

    def addAtTail(self, val: int) -> None:
        if self.tail is not None:
            self.tail.next = LinkNode(val, None, self.tail)
            self.tail = self.tail.next
        else:
            self.tail = self.head = LinkNode(val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index == 0: self.addAtHead(val)
        else:
            if self.head is not None:
                curr = self.head.next
                prev = self.head
                i = 1
                while curr is not None:
                    if i == index:
                        newNode = LinkNode(val, curr, prev)
                        prev.next = curr.prev = newNode
                        return
                    prev = curr
                    curr = curr.next
                    i += 1
                if i == index:
                    newNode = LinkNode(val, None, prev)
                    prev.next = newNode
                    self.tail = newNode

    def deleteAtIndex(self, index: int) -> None:
        if self.head is not None:
            if index == 0:
                temp = self.head
                self.head = self.head.next
                if self.head is not None:
                    self.head.prev = None
                    temp.next = None
                else: self.tail = None
            else:
                curr = self.head.next
                prev = self.head
                i = 1
                while curr is not None:
                    if i == index:
                        if curr is self.tail:
                            self.tail = prev
                            self.tail.next = None
                        else:
                            prev.next = curr.next
                            if curr.next is not None:
                                curr.next.prev = prev
                            curr.next = curr.prev = None
                        return
                    prev = curr
                    curr = curr.next
                    i += 1



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
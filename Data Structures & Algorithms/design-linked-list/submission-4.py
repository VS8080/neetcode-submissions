class LinkNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# For singly-linked lists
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
            self.head = LinkNode(val, self.head)
        else:
            self.tail = self.head = LinkNode(val)

    def addAtTail(self, val: int) -> None:
        if self.tail is not None:
            self.tail.next = LinkNode(val)
            self.tail = self.tail.next
        else:
            self.tail = self.head = LinkNode(val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index == 0: addAtHead(val)
        else:
            if self.head is not None:
                prev = self.head
                curr = prev.next
                i = 1
                while curr is not None:
                    if i == index:
                        newNode = LinkNode(val, curr)
                        prev.next = newNode
                    prev = curr
                    curr = curr.next
                    i += 1
                if i == index:
                    newNode = LinkNode(val)
                    prev.next = newNode
                    self.tail = newNode

    def deleteAtIndex(self, index: int) -> None:
        if self.head is not None:
            if index == 0:
                self.head = self.head.next
            else:
                prev = self.head
                curr = prev.next
                i = 1
                while curr is not None:
                    if i == index:
                        if curr is self.tail:
                            self.tail = prev
                        prev.next = curr.next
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
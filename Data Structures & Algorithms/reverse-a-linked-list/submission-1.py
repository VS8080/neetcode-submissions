# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None: return None

        rev = []
        curr = head
        while curr != None:
            rev.append(curr.val)
            curr = curr.next
        curr = head
        while curr != None:
            curr.val = rev.pop()
            curr = curr.next
        return head
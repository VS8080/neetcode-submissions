# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None: return list2
        if list2 is None: return list1

        lst = ListNode()
        curr = None
        curr1 = list1
        curr2 = list2
        while curr1 is not None or curr2 is not None:
            if curr is None: curr = lst
            else:
                curr.next = ListNode()
                curr = curr.next
            if curr2.val <= curr1.val: 
                curr.val = curr2.val
                curr2 = curr2.next
            else:
                curr.val = curr1.val
                curr1 = curr1.next
            if curr2 is None:
                curr.next = curr1
                break
            elif curr1 is None:
                curr.next = curr2
                break
        return lst
        
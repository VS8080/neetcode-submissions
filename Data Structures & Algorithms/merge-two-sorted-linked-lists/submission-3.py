# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None: return list2
        elif list2 is None: return list1

        lst = ListNode()
        curr = lst
        if list2.val <= list1.val: 
            curr.val = list2.val
            curr2 = list2.next
            curr1 = list1
        else:
            curr.val = list1.val
            curr1 = list1.next
            curr2 = list2

        while curr1 is not None or curr2 is not None:
            if curr2 is None:
                curr.next = curr1
                break
            elif curr1 is None:
                curr.next = curr2
                break

            curr.next = ListNode()
            curr = curr.next
            if curr2.val <= curr1.val: 
                curr.val = curr2.val
                curr2 = curr2.next
            else:
                curr.val = curr1.val
                curr1 = curr1.next
        return lst
        
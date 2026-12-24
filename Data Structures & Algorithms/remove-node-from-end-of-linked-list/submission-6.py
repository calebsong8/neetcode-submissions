# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = head
        length = 0
        while dummy:
            length += 1
            dummy = dummy.next

        toRemove = length - n
        if toRemove == 0:
            return head.next

        curr = head
        for i in range(length-1):
            if i == toRemove - 1:
                curr.next = curr.next.next
                break
            curr = curr.next
        
        return head
        
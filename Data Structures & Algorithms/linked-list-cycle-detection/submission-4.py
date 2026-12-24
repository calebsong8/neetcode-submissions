# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None or head.next == None:
            return False
        first = head.next
        second = head.next.next
        while first and second and second.next:
            if first == second:
                return True
            first = first.next
            second = second.next.next
        
        return False
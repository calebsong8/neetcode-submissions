# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
        get half of list
        get a reversed copy of second half of list
        link the two lists together
        '''
        
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        prev = None
        
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        reverse = prev

        while reverse:
            temp1 = head.next
            temp2 = reverse.next
            head.next = reverse
            reverse.next = temp1
            head = temp1
            reverse = temp2

        

        

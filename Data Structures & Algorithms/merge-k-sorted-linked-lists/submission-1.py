# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        '''
        start with a base node
        make a new list of nodes that are sorted 1+2, 3+4, etc. etc.
        for loop to iterate through until i < len(lists)
            do the while first and second to account for if either list is none
            if not lists[i+1] then just add lists[i] to the new list
        recurse on the new list
        base case: length of list is one, in which case return val in list
        '''
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]

        reducedLists = []

        for i in range(0, len(lists), 2):
            if i + 1 == len(lists):
                reducedLists.append(lists[i])
                continue

            dummy = node = ListNode()
            first = lists[i]
            second = lists[i+1]

            while first and second:
                if first.val < second.val:
                    node.next = first
                    first = first.next
                else:
                    node.next = second
                    second = second.next
                node = node.next
            
            node.next = first or second

            reducedLists.append(dummy.next)
        
        return self.mergeKLists(reducedLists)
            
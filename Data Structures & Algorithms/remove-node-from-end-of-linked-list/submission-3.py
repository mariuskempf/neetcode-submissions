# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        

        # Only one node, and n=1 given n >= 1
        if not head.next:
            return None

        first_pointer = second_pointer = head

        # move leading poitner n ahead
        for _ in range(n):
            first_pointer = first_pointer.next
        
        if first_pointer == None:
            # "remove" initial head
            return head.next

        while first_pointer.next != None:
            first_pointer = first_pointer.next
            second_pointer = second_pointer.next

        second_pointer.next = second_pointer.next.next

        return head


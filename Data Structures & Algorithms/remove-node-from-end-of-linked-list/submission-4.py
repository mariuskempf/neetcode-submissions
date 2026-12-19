# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        

        dummy = ListNode(val=-1, next = head)

        leader =  trailer = dummy

        # Move leader ahead
        for _ in range(n):
            leader = leader.next
            
            # check if n is large then the lenght of the ll
            if not leader:
                # return head
                return dummy.next
            
        # walk leader to last node
        while leader.next:
            leader = leader.next
            trailer = trailer.next

        trailer.next = trailer.next.next

        return dummy.next
        
        
        

        
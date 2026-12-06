# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(next=head)

        leader = dummy
        trailer = dummy
        counter = 1

        while True:
            # move leader ahead
            leader = leader.next
            
            # move trailer ahead
            if counter > n:
                trailer = trailer.next

            counter += 1

            if not leader.next:
                # skip connection ("drop" Nth from the end)
                trailer.next = trailer.next.next
                break


        return dummy.next
        
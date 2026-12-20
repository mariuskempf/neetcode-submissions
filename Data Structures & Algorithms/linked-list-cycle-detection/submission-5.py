# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if not head:
            return False
        
        slow = fast = head

        # two cases
        # no circle --> fast runs into last node (fast.next == None)
        # circle    -->  fast == slow at some point. (fast.next is never reached()

        # while not on the last node
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            # check for circle
            if slow == fast:
                return True
        
        # Fast reached end, so no circle
        return False

        
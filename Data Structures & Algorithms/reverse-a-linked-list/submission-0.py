# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        curr_node = head
        prev_node = None

        # walk through list
        while curr_node:
            # keep the reference forward
            next_node = curr_node.next
            curr_node.next = prev_node

            # move to next
            prev_node = curr_node # *
            curr_node = next_node

        # when curr_node get's zero, we have the head (stored as prev_node *)
        return prev_node
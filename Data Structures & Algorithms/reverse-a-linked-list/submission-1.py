# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # Base Cases
        if not head:
            return head
        
        if not head.next:
            return head

        new_head = self.reverseList(head = head.next)
        head.next.next = head   # point next's element next to yourself
        head.next = None        # set yourself's next to None

        return new_head

        
        
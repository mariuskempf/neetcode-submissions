# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        

        pointerA = headA
        pointerB = headB

        while pointerA != pointerB:

            # the following adds the other list as soon as the fist list
            # is done (pointer points to None)
            
            if pointerA:
                pointerA = pointerA.next
            else:
                pointerA = headB
            
            if pointerB:
                pointerB = pointerB.next
            else:
                pointerB = headA
        
        # it's going to be a node or None (if no intersection they both reach none at the same time)
        return pointerA
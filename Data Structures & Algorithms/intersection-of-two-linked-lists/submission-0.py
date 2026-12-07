# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:

        pointer_a = headA
        pointer_b = headB

        while pointer_a != pointer_b:

            # pointer_a = pointer_a.next if pointer_a.next else headB
            # pointer_b = pointer_b.next if pointer_b.next else headA
            #
            # Bug!
            # None == None should end the loop
            # that happens, when both reach the end - so we need to include the "None" node instead of jumping
            # to the other list from the last node!
            pointer_a = pointer_a.next if pointer_a else headB
            pointer_b = pointer_b.next if pointer_b else headA

        return pointer_a
        # or pointer_b - both should point to the same, or both to None
        
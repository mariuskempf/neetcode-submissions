# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # Using hashset pattern
        # Time O(n) - worst case we go through all n elements (guaranteed)
        # Space O(n) - same here, we save each element in the hashset

        # visited = set()
        # node = head

        # # Either we revisit, or not - if not pointer ends up on None
        # while node:
        #     if node in visited:
        #         return True
            
        #     visited.add(node)
        
        #     # point to next node
        #     node = node.next
        
        # return False

        slow = fast = head

        # guarantees there is no nullpointer
        while fast and fast.next:
            slow = slow.next        # move 1 step
            fast = fast.next.next   # move 2 steps
            
            if slow == fast:
                return True
        
        return False


        

        
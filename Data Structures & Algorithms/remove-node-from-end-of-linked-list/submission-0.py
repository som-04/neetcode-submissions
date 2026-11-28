# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(0,head)
        left = dummy
        right = head


        # to maintain a len of n between l and r pointers.
        while n>0 and right:
            right = right.next
            n-=1
        
        # move l and r pointers till right is at null.
        while right:
            left = left.next
            right = right.next
        
        # left.next will point to the node in front of the next node.
        left.next = left.next.next

        return dummy.next

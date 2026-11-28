# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        maxval = 0
        slow = fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        prev =None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp
        left, right = head, prev
        while right:
            maxval = max(left.val + right.val, maxval)
            left = left.next
            right = right.next
        return maxval
        
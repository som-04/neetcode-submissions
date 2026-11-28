# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        dummy = ListNode(0, head)
        # prev, curr = dummy, head

        # while curr:
        #     nxt = curr.next
        #     if curr.val == val:
        #         prev.next = nxt
        #     else:
        #         prev = curr
        #     curr = nxt
        cur = dummy
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
            else:
                cur = cur.next

        return dummy.next
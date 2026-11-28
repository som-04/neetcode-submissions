# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        second_list = slow.next
        prev = slow.next = None

        while second_list:
            temp = second_list.next
            second_list.next=prev
            prev = second_list
            second_list = temp
            
        first_list, second_list = head, prev
        while second_list:
            temp1, temp2 = first_list.next, second_list.next
            first_list.next=second_list
            second_list.next=temp1  
            first_list,second_list = temp1, temp2


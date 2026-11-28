"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        store = {None:None}
        current = head

        while current:
            copy = Node(current.val)
            store[current] = copy
            current = current.next
        
        current = head
        while current:
            copy = store[current]
            copy.next = store[current.next]
            copy.random = store[current.random]

            current = current.next
        return store[head]

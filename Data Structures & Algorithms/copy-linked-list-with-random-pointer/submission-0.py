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
        mydict = {None:None}
        current =  head

        while current:
            copy_of_node = Node(current.val)
            mydict[current] = copy_of_node
            current = current.next
        
        current = head
        while current:
            copy_of_node = mydict[current]
            copy_of_node.next = mydict[current.next]
            copy_of_node.random = mydict[current.random]
            current = current.next
        return mydict[head]
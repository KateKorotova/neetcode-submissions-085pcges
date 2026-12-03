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
        hashmap = defaultdict(lambda: Node(0))
        hashmap[None] = None
        curr = head
        while curr:
            hashmap[curr].val = curr.val 
            hashmap[curr].next = hashmap[curr.next] 
            hashmap[curr].random = hashmap[curr.random] 
            curr = curr.next
        return hashmap[head]
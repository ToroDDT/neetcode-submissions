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
        oldToNew = {}
        def dfs(head)-> Node:
            if head is None:
                return head

            copy = Node(head.val)
            oldToNew[head] = copy
            copy.next = dfs(head.next)
            if head.random not in oldToNew:
                copy.random = None
            else:
                copy.random = oldToNew[head.random]

            return copy
        return dfs(head)
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head.next is None:
            return None
        counter = [n]
        dummy = ListNode()
        dummy.next = head
        def dfs(head):
            if head is None:
                return 
            dfs(head.next)
            if counter[0] == 0:
                tmp = head.next.next
                head.next = None
                head.next = tmp
            counter[0] = counter[0] - 1
        dfs(dummy)
        return dummy.next 

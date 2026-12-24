# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        size = 0
        while cur is not None:
            size += 1
            cur = cur.next

        middle = size // 2
        res = head
        for _ in range(middle):
            res = res.next
        return res 
        
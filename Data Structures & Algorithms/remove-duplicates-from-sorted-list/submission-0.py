# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head

        l, r = 0, 0
        prev = head
        cur = head
        res = ListNode(head.val)
        tmp = res
        while cur is not None:
            if cur.val != prev.val:
                l = r
                prev = cur
                new_node = ListNode(cur.val)
                tmp.next = new_node
                tmp = tmp.next
            cur = cur.next
            r += 1
        return res
        
        
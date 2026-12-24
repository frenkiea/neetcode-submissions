# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:        
        if head is None:
            return head

        dummy = ListNode(val=None, next = head)
        prev = dummy
        cur = head
        while cur is not None:
            if cur.val == val:
                prev.next = cur.next
            else:
                prev = cur                
            cur = cur.next

        head = dummy.next
        return head 

        
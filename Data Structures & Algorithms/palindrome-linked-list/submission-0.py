# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        def copy(head):
            prev = ListNode(val=head.val)
            temp = prev
            cur = head.next
            while cur is not None:
                new_node = ListNode(val=cur.val)
                prev.next = new_node
                prev = new_node
                cur = cur.next
            return temp

        def reverse(head):
            prev = None
            cur = head
            while cur is not None:
                next_node = cur.next
                cur.next = prev
                prev = cur
                cur = next_node
            return prev
        
        def check_similar(head1, head2):
            cur1, cur2 = head1, head2
            while cur1 is not None:
                if cur1.val != cur2.val:
                    return False
                cur1 = cur1.next
                cur2 = cur2.next
            return True
        
        if (head is None) or (head.next is None):
            return True

        new_lst = copy(head)
        reversed_new_lst = reverse(new_lst)
        return check_similar(reversed_new_lst, head)

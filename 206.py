# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head:
            return head
        cur, last = head, None
        while cur.next:
            n = cur.next
            cur.next = last
            last = cur
            cur = n
        cur.next = last
        return cur

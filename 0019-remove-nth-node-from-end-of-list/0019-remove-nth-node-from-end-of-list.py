# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        count=0
        tail=head
        while tail:
           count+=1
           tail=tail.next
        #now count contains the length of the ll
        req_val=count-n
        temp=head
        if req_val==0:
            return head.next
            
        for i in range(req_val-1):
            temp=temp.next
        temp.next=temp.next.next
        return head

         
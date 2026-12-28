# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        
        fast=head
        slow=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        curr=slow.next
        slow.next=None #this is where the second half starts and that will point to none
        prev=None
        #reversing the second half
        
        while curr:
            upcom=curr.next
            curr.next=prev
            prev=curr
            curr=upcom
        #merging the both(now prev is the new head of second half)
        first=head
        second=prev
        while second: #because the second list might be smaller
            temp1,temp2=first.next,second.next
            first.next=second
            second.next=temp1
            first,second=temp1,temp2
        
        
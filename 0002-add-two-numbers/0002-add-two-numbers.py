# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        arr1=[]
        arr2=[]
        while l1:
            arr1.append(l1.val)
            l1=l1.next
        while l2:
            arr2.append(l2.val)
            l2=l2.next
        arr1=arr1[::-1]
        arr2=arr2[::-1]
        Tot=int("".join(map(str, arr1)))+int("".join(map(str, arr2)))
        Li=list(map(int, str(Tot)))
        Li=Li[::-1]
        head = ListNode(Li[0])
        curr = head
        i = 1
        while i < len(Li):
            curr.next = ListNode(Li[i])
            curr = curr.next
            i += 1
        return head
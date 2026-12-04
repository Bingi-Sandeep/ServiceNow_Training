#21 Merge Two Sorted Linked Lists
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

def mergeTwoLists(list1, list2):
        p1 = list1
        p2 = list2

        p = ListNode(-1)
        tp = p

        while p1 and p2:
            if p1.val <= p2.val:
                p.next = p1
                p1 = p1.next
            else:
                p.next = p2
                p2 = p2.next
            p = p.next

        if p1:
            p.next = p1
        else:
            p.next = p2

        return tp.next
print(mergeTwoLists([1,2,4],[1,3,4]))
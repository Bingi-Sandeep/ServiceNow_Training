#206 Reverse Linked List
def reverseList(head):
        prev = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev
print(reverseList([1,2,3,4,5]))

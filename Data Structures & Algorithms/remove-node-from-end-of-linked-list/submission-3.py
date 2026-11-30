# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head.next is None:
            return None

        nodes = {}
        i = 0

        node = head
        while node:
            nodes[i] = node
            node = node.next
            i += 1
        
        nodeLen = len(nodes)

        if n == nodeLen:        #If n is head
            return nodes[1]
        elif n == 1:            #If n is tail
            nodes[nodeLen-2].next = None
        else:
            x = nodeLen - n
            front = x-1
            back = x+1
            nodes[front].next = nodes[back]
        return nodes[0]
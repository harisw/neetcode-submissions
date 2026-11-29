# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # records = []
        
        # node = head
        # while node:
        #     records.append(node)

        #     node = node.next

        # if len(records) == 0:
        #     return None

        # for i in range(len(records)-1, 0, -1):                
        #     records[i].next = records[i-1]
        # records[0].next = None

        # return records[-1]

        node = head
        prevNode = None
        while node:
            newNode = node.next
            node.next = prevNode
            prevNode = node
            
            node = newNode

        return prevNode

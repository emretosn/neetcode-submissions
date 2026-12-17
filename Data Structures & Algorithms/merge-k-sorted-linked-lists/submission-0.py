# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapq.heapify(heap)

        head = ListNode()
        cur = head
        while heap:
            _, i, node = heapq.heappop(heap) 
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
            
            cur.next = node
            cur = node

        return head.next
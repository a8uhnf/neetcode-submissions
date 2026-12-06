# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ss = ListNode()
        s = ss
        t1 = l1
        t2 = l2
        cnt = 0

        n1 = 0
        n2 = 0
        while t1 is not None:
            n1 += int(t1.val * 10 ** cnt)
            cnt+=1
            t1 = t1.next
        # print(n1)
        cnt = 0
        while t2 is not None:
            n2 += int(t2.val * 10 ** cnt)
            t2 = t2.next
            cnt += 1

        sum = n1 + n2
        # print(sum)
        str_num = str(sum)
        for i in range(len(str_num)-1, -1, -1):
            # print(str_num[i])
            s.val = int(str_num[i])
            if i >= 1:
                s.next = ListNode()
            s = s.next

        # for k,v in enumerate(str(sum)):
        #     print(v)
        #     s.val = int(v)
        #     if k < len(str(sum)):
        #         s.next = ListNode()
        #     s = s.next
        # while sum > 0:
        #     rem = sum % 10
        #     # print(rem)
        #     # print(f"rem {rem}")
        #     s.val = rem
        #     sum = int(sum/10)
        #     if sum != 0:
        #         s.next = ListNode()
            
        #     s = s.next
        #     # s = ListNode()

            


        return ss

        
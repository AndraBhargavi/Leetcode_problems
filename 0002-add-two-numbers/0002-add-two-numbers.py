# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        new_node=ListNode(-1)
        new_head=new_node
        temp=new_node
        temp1=l1
        
        temp2=l2

        carry=0
        while temp1 or temp2 or carry:
            sum1=carry
            if temp1:
                sum1+=temp1.val
                temp1=temp1.next
            if temp2:
                sum1+=temp2.val
                temp2=temp2.next
            
            temp.next=ListNode(sum1%10)
            temp=temp.next
            carry=sum1//10
        return new_head.next
        
        
        

           

    


        
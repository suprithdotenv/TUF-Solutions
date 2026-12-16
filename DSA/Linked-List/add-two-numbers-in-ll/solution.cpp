/*
Definition of singly linked list:
class ListNode{
  public:
    int data;
    ListNode *next;
    ListNode() : data(0), next(nullptr) {}
    ListNode(int x) : data(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : data(x), next(next) {}
};
*/

class Solution {
public:
    ListNode* addTwoNumbers(ListNode* linkedList1, ListNode* linkedList2) {
        ListNode dummy; ListNode* t=&dummy; int carry=0;
        ListNode *a=linkedList1, *b=linkedList2;
        while(a || b || carry){
            int s=carry; if(a){s+=a->data; a=a->next;} if(b){s+=b->data; b=b->next;}
            t->next=new ListNode(s%10); t=t->next; carry=s/10;
        }
        return dummy.next;
    }
};
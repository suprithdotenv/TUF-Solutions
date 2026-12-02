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
        ListNode* insertAtKthPosition(ListNode* &head, int X, int K) {
            
            ListNode* newNode = new ListNode(X);

        if(K==1)
        {

            newNode->next = head;

            return newNode;
            
        }


            ListNode* temp  = head;

            for(int i = 0;i<K-2;i++)
            {
                temp = temp->next;   
            }


            ListNode* temp1 = new ListNode(X);

            temp1->next = temp->next;
            temp->next = temp1;


            return head;


        }
};
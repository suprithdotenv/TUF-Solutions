

// class ListNode{
//   public:
//     int data;
//     ListNode *next;
//     ListNode() : data(0), next(nullptr) {}
//     ListNode(int x) : data(x), next(nullptr) {}
//     ListNode(int x, ListNode *next) : data(x), next(next) {}
// };


class Solution {
    public:
        ListNode* deleteTail(ListNode* &head) {
            //your code goes here

            if(head!=NULL)
            {
                if(head->next == NULL)
                {
                    delete head;
                    head = NULL;
                }

                else
                {
                    ListNode* curr = head;
                    ListNode* prev = NULL;


                    while(curr->next!=NULL)
                    {

                        prev = curr;
                        curr = curr->next;

                    }


                    delete curr;
                    prev->next = NULL;
                }
            }

        return head;



        }
};
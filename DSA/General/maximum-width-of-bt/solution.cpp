/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int data;
 *     TreeNode *left;
 *     TreeNode *right;
 *      TreeNode(int val) : data(val) , left(nullptr) , right(nullptr) {}
 * };
 **/

class Solution {
public:
    long long int widthOfBinaryTree(TreeNode* root) {
        if(!root) return 0;
        long long best=0;
        queue<pair<TreeNode*, unsigned long long>> q; q.push({root,0});
        while(!q.empty()){
            int sz=q.size(); unsigned long long base=q.front().second, first=0, last=0;
            for(int i=0;i<sz;i++){
                auto [n,id]=q.front(); q.pop();
                unsigned long long cur=id-base;
                if(i==0) first=cur; if(i==sz-1) last=cur;
                if(n->left) q.push({n->left, 2*cur+1});
                if(n->right) q.push({n->right, 2*cur+2});
            }
            best=max(best,(long long)(last-first+1));
        }
        return best;
    }
};
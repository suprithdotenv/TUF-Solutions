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
    bool mir(TreeNode* a, TreeNode* b){
        if(!a || !b) return a==b;
        return a->data==b->data && mir(a->left,b->right) && mir(a->right,b->left);
    }
    bool isSymmetric(TreeNode* root) {
        return !root || mir(root->left, root->right);
    }
};
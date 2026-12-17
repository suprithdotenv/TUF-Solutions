class Solution{
	public:
		vector<int> preorder(TreeNode* root){
            vector<int> res; TreeNode* cur=root;
            while(cur){
                if(!cur->left){ res.push_back(cur->data); cur=cur->right; }
                else { TreeNode* p=cur->left; while(p->right && p->right!=cur) p=p->right;
                    if(!p->right){ p->right=cur; res.push_back(cur->data); cur=cur->left; }
                    else { p->right=nullptr; cur=cur->right; } }
            }
            return res;
		}
};
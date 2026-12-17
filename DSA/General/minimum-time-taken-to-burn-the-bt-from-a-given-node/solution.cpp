class Solution{
	public:
		int timeToBurnTree(TreeNode* root, int start){
            if(!root) return 0;
            unordered_map<TreeNode*,TreeNode*> par; TreeNode* tgt=nullptr;
            queue<TreeNode*> q; q.push(root); par[root]=nullptr;
            while(!q.empty()){ auto n=q.front(); q.pop(); if(n->data==start && !tgt) tgt=n;
                if(n->left){par[n->left]=n; q.push(n->left);} if(n->right){par[n->right]=n; q.push(n->right);} }
            if(!tgt) return 0;
            unordered_set<TreeNode*> vis; q.push(tgt); vis.insert(tgt); int t=-1;
            while(!q.empty()){ int sz=q.size(); t++;
                while(sz--){ auto n=q.front(); q.pop();
                    for(TreeNode* nb:{n->left,n->right,par[n]}) if(nb && !vis.count(nb)){vis.insert(nb); q.push(nb);} } }
            return t;
		}
};
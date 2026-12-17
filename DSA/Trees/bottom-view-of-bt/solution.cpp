class Solution {
  public:
    vector <int> bottomView(TreeNode *root){
        vector<int> res; if(!root) return res;
        map<int,int> mp; queue<pair<TreeNode*,int>> q; q.push({root,0});
        while(!q.empty()){ auto [n,x]=q.front(); q.pop(); mp[x]=n->data;
            if(n->left) q.push({n->left,x-1}); if(n->right) q.push({n->right,x+1}); }
        for(auto &p:mp) res.push_back(p.second);
        return res;
    }
};
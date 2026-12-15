class Solution {
public:
    string serialize(TreeNode* root) {
        string s;
        function<void(TreeNode*)> go=[&](TreeNode* n){
            if(!n){ s+="#,"; return; }
            s+=to_string(n->data)+",";
            go(n->left); go(n->right);
        };
        go(root);
        return s;
    }
    TreeNode* deserialize(string data) {
        size_t pos=0;
        function<TreeNode*()> build=[&]()->TreeNode*{
            if(pos>=data.size()) return nullptr;
            size_t c=data.find(',',pos);
            string tok=data.substr(pos,c-pos);
            pos=c+1;
            if(tok=="#") return nullptr;
            TreeNode* n=new TreeNode(stoi(tok));
            n->left=build();
            n->right=build();
            return n;
        };
        return build();
    }
};
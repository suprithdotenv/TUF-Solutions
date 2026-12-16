class Solution{
public:
    vector<int> p;
    int f(int x){ return p[x]==x?x:p[x]=f(p[x]); }
    vector<vector<string>> accountsMerge(vector<vector<string>> accounts){
        int n=accounts.size(); p.resize(n); for(int i=0;i<n;i++)p[i]=i;
        unordered_map<string,int> own;
        for(int i=0;i<n;i++) for(int j=1;j<(int)accounts[i].size();j++){
            auto it=own.find(accounts[i][j]);
            if(it==own.end()) own[accounts[i][j]]=i;
            else { int a=f(i), b=f(it->second); if(a!=b) p[a]=b; }
        }
        map<int, set<string>> g;
        for(auto &e: own) g[f(e.second)].insert(e.first);
        vector<vector<string>> res;
        for(auto &kv: g){ vector<string> r{accounts[kv.first][0]}; r.insert(r.end(), kv.second.begin(), kv.second.end()); res.push_back(r);} 
        return res;
    }
};
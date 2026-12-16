class Solution {
public:
    int countComponents(int n, vector<vector<int>> edges) {
        vector<int> p(n); for(int i=0;i<n;i++) p[i]=i;
        function<int(int)> f=[&](int x){ while(p[x]!=x){p[x]=p[p[x]]; x=p[x];} return x; };
        int comps=n;
        for(auto &e: edges){ int a=f(e[0]), b=f(e[1]); if(a!=b){p[a]=b; comps--;} }
        return comps;
    }
};
class Solution {
public:
    vector<int> p;
    int f(int x){ while(p[x]!=x){ p[x]=p[p[x]]; x=p[x]; } return x; }
    bool validTree(int n, vector<vector<int>> edges) {
        if((int)edges.size()!=n-1) return false;
        p.assign(n,0); for(int i=0;i<n;i++) p[i]=i;
        for(auto &e: edges){ int a=f(e[0]), b=f(e[1]); if(a==b) return false; p[a]=b; }
        return true;
    }
};
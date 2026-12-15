class Solution {
public:
    string findOrder(string dict[], int N, int K) {
        vector<vector<int>> adj(K);
        vector<int> indeg(K,0);
        for(int i=0;i+1<N;i++){
            const string &a=dict[i], &b=dict[i+1];
            int len=min(a.size(),b.size()), j=0;
            while(j<len && a[j]==b[j]) j++;
            if(j==len){ if(a.size()>b.size()) return ""; continue; }
            int u=a[j]-'a', v=b[j]-'a';
            if(u<K && v<K){ adj[u].push_back(v); indeg[v]++; }
        }
        queue<int> q;
        for(int i=0;i<K;i++) if(!indeg[i]) q.push(i);
        string res;
        while(!q.empty()){
            int u=q.front(); q.pop(); res+=char('a'+u);
            for(int v:adj[u]) if(--indeg[v]==0) q.push(v);
        }
        if((int)res.size()<K) return "";
        return res;
    }
};
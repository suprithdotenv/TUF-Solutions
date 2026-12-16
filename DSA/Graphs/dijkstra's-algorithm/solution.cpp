class Solution{
public:
    vector<int> dijkstra(int V, vector<vector<int>> edges, int S) {
        vector<vector<pair<int,int>>> adj(V);
        for(auto &e: edges){ adj[e[0]].push_back({e[1],e[2]}); adj[e[1]].push_back({e[0],e[2]}); }
        const long long INF=1e18; vector<long long> d(V,INF); d[S]=0;
        priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<>> pq; pq.push({0,S});
        while(!pq.empty()){
            auto [du,u]=pq.top(); pq.pop(); if(du>d[u]) continue;
            for(auto [v,w]: adj[u]) if(du+w<d[v]){ d[v]=du+w; pq.push({d[v],v}); }
        }
        vector<int> res(V);
        for(int i=0;i<V;i++) res[i]= d[i]==INF ? 1000000000 : (int)d[i];
        return res;
    }
};
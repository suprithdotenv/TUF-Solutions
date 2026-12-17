class Solution {
public:
	vector<int> bellman_ford(int V, vector<vector<int>>& edges, int S) {
        const int INF=1e9;
        vector<int> d(V,INF); d[S]=0;
        for(int i=0;i<V-1;i++){ bool ch=false;
            for(auto &e:edges) if(d[e[0]]!=INF && d[e[0]]+e[2]<d[e[1]]){ d[e[1]]=d[e[0]]+e[2]; ch=true; }
            if(!ch) break; }
        for(auto &e:edges) if(d[e[0]]!=INF && d[e[0]]+e[2]<d[e[1]]) return {-1};
        return d;
	}
};
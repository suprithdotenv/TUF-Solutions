class Solution{
public:
    int CheapestFlight(int n, vector<vector<int>>  flights,
                       int src, int dst, int K) {
        const long long INF=LLONG_MAX/4;
        vector<long long> d(n,INF);
        d[src]=0;
        for(int i=0;i<=K;i++){
            vector<long long> nd=d;
            for(auto &f:flights){
                if(d[f[0]]<INF && d[f[0]]+f[2]<nd[f[1]]) nd[f[1]]=d[f[0]]+f[2];
            }
            d=nd;
        }
        return d[dst]>=INF?-1:(int)d[dst];
    }
};
class Solution {
public:
    int ninjaTraining(vector<vector<int>>  matrix) {
        int a=0,b=0,c=0;
        for(auto &r:matrix){ int na=r[0]+max(b,c), nb=r[1]+max(a,c), nc=r[2]+max(a,b); a=na;b=nb;c=nc; }
        return max({a,b,c});
    }
};
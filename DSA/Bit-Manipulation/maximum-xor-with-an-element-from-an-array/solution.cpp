class Solution {
	public:
    	vector<int> maximizeXor(vector<int>& nums, vector<vector<int> >& queries) {
            sort(nums.begin(),nums.end());
            int q=queries.size(); vector<int> idx(q), ans(q,-1);
            iota(idx.begin(),idx.end(),0);
            sort(idx.begin(),idx.end(),[&](int a,int b){return queries[a][1]<queries[b][1];});
            vector<array<int,2>> t(1); t.reserve(nums.size()*31+2); t[0]={0,0};
            auto ins=[&](int x){int c=0; for(int b=30;b>=0;b--){int bit=(x>>b)&1; if(!t[c][bit]){t[c][bit]=t.size(); t.push_back({0,0});} c=t[c][bit];}};
            size_t j=0;
            for(int id:idx){ int x=queries[id][0], m=queries[id][1];
                while(j<nums.size()&&nums[j]<=m) ins(nums[j++]);
                if(j==0) continue;
                int c=0,r=0; for(int b=30;b>=0;b--){int bit=(x>>b)&1; if(t[c][!bit]){r|=1<<b; c=t[c][!bit];} else c=t[c][bit];}
                ans[id]=r; }
            return ans;
    	}
};
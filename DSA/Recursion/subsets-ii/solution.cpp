class Solution {
public:
    void go(int i, vector<int>& nums, vector<int>& cur, vector<vector<int>>& res){
        res.push_back(cur);
        for(int j=i;j<(int)nums.size();j++){ if(j>i && nums[j]==nums[j-1]) continue; cur.push_back(nums[j]); go(j+1,nums,cur,res); cur.pop_back(); }
    }
    vector<vector<int> > subsetsWithDup(vector<int>& nums) {
        sort(nums.begin(),nums.end()); vector<vector<int>> res; vector<int> cur; go(0,nums,cur,res); return res;
    }
};
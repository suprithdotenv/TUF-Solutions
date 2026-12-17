class Solution {
  public:
    vector<vector<int>> mergeOverlap(vector<vector<int>>& arr) {
        sort(arr.begin(),arr.end());
        vector<vector<int>> res;
        for(auto &v:arr){ if(!res.empty() && v[0]<=res.back()[1]) res.back()[1]=max(res.back()[1],v[1]); else res.push_back(v); }
        return res;
    }
};
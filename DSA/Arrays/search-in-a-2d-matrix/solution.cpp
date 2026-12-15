class Solution{
public:
    bool searchMatrix(vector<vector<int>> mat, int target){
        if(mat.empty()||mat[0].empty()) return false;
        int n=mat.size(), m=mat[0].size();
        long long lo=0, hi=(long long)n*m-1;
        while(lo<=hi){
            long long mid=(lo+hi)/2;
            int v=mat[mid/m][mid%m];
            if(v==target) return true;
            if(v<target) lo=mid+1; else hi=mid-1;
        }
        return false;
    }
};
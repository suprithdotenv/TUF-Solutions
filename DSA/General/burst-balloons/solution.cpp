class Solution {
public:
    int maxCoins(vector<int> nums){
        int n=nums.size();
        vector<int> a(n+2,1);
        for(int i=0;i<n;i++) a[i+1]=nums[i];
        vector<vector<int>> dp(n+2, vector<int>(n+2,0));
        for(int len=1;len<=n;len++){
            for(int l=1;l+len-1<=n;l++){
                int r=l+len-1, best=0;
                for(int k=l;k<=r;k++)
                    best=max(best, a[l-1]*a[k]*a[r+1]+dp[l][k-1]+dp[k+1][r]);
                dp[l][r]=best;
            }
        }
        return dp[1][n];
    }
};
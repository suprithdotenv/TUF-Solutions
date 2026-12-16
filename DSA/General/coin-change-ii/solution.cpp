class Solution {
  public:
   int count(vector<int> coins, int N, int amount) {
        const long long MOD=1000000007LL;
        vector<long long> dp(amount+1,0); dp[0]=1;
        for(int c: coins) for(int a=c;a<=amount;a++) dp[a]=(dp[a]+dp[a-c])%MOD;
        return (int)dp[amount];
    }
};
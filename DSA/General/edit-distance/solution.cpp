class Solution {
public:
    int editDistance(string start, string target) {
        int n=start.size(), m=target.size();
        vector<int> prev(m+1), cur(m+1);
        for(int j=0;j<=m;j++) prev[j]=j;
        for(int i=1;i<=n;i++){
            cur[0]=i;
            for(int j=1;j<=m;j++){
                if(start[i-1]==target[j-1]) cur[j]=prev[j-1];
                else cur[j]=1+min({prev[j-1],prev[j],cur[j-1]});
            }
            swap(prev,cur);
        }
        return prev[m];
    }
};
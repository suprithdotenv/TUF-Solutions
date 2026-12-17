class Solution {
public:
	void shortestDistance(vector<vector<int>>& matrix) {
        int n=matrix.size(); const int INF=1e9;
        for(auto &r:matrix) for(auto &x:r) if(x==-1) x=INF;
        for(int k=0;k<n;k++) for(int i=0;i<n;i++) if(matrix[i][k]<INF) for(int j=0;j<n;j++)
            if(matrix[k][j]<INF) matrix[i][j]=min(matrix[i][j],matrix[i][k]+matrix[k][j]);
        for(auto &r:matrix) for(auto &x:r) if(x>=INF) x=-1;
	}
};
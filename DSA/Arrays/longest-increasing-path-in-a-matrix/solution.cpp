class Solution {
public:
    int longestIncreasingPath(vector<vector<int>> matrix) {
        int m=matrix.size(); if(!m) return 0; int n=matrix[0].size();
        vector<vector<int>> indeg(m, vector<int>(n,0));
        int dr[4]={1,-1,0,0}, dc[4]={0,0,1,-1};
        for(int i=0;i<m;i++) for(int j=0;j<n;j++) for(int d=0;d<4;d++){
            int x=i+dr[d], y=j+dc[d];
            if(x>=0&&y>=0&&x<m&&y<n&&matrix[x][y]<matrix[i][j]) indeg[i][j]++;
        }
        queue<pair<int,int>> q;
        for(int i=0;i<m;i++) for(int j=0;j<n;j++) if(!indeg[i][j]) q.push({i,j});
        int len=0;
        while(!q.empty()){
            len++; int sz=q.size();
            while(sz--){
                auto [i,j]=q.front(); q.pop();
                for(int d=0;d<4;d++){ int x=i+dr[d], y=j+dc[d];
                    if(x>=0&&y>=0&&x<m&&y<n&&matrix[x][y]>matrix[i][j] && --indeg[x][y]==0) q.push({x,y}); }
            }
        }
        return len;
    }
};
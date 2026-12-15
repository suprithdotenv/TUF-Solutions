class Solution {
public:
    vector<vector<string> > solveNQueens(int n) {
        vector<vector<string>> res;
        vector<string> b(n, string(n,'.'));
        vector<bool> col(n,false), d1(2*n,false), d2(2*n,false);
        function<void(int)> go=[&](int r){
            if(r==n){ res.push_back(b); return; }
            for(int c=0;c<n;c++){
                if(col[c]||d1[r-c+n]||d2[r+c]) continue;
                col[c]=d1[r-c+n]=d2[r+c]=true; b[r][c]='Q';
                go(r+1);
                col[c]=d1[r-c+n]=d2[r+c]=false; b[r][c]='.';
            }
        };
        go(0);
        return res;
    }
};
class Solution {
public:
    int row[9], col[9], box[9];
    vector<pair<int,int>> empty;
    bool go(vector<vector<char>>& b, int idx){
        if(idx==(int)empty.size()) return true;
        int r=empty[idx].first, c=empty[idx].second, bx=(r/3)*3+c/3;
        int used=row[r]|col[c]|box[bx];
        for(int d=0; d<9; d++) if(!(used>>d & 1)){
            int m=1<<d; row[r]|=m; col[c]|=m; box[bx]|=m; b[r][c]='1'+d;
            if(go(b,idx+1)) return true;
            row[r]^=m; col[c]^=m; box[bx]^=m; b[r][c]='.';
        }
        return false;
    }
    void solveSudoku(vector<vector<char>>& board) {
        for(int i=0;i<9;i++){row[i]=col[i]=box[i]=0;}
        empty.clear();
        for(int r=0;r<9;r++) for(int c=0;c<9;c++){
            if(board[r][c]=='.') empty.push_back({r,c});
            else { int m=1<<(board[r][c]-'1'); row[r]|=m; col[c]|=m; box[(r/3)*3+c/3]|=m; }
        }
        go(board,0);
    }
};
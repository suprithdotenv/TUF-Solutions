class Solution {
public:
    int characterReplacement(string s, int k) {
        int cnt[256]={0}; int l=0, mx=0, best=0;
        for(int r=0;r<(int)s.size();r++){
            mx=max(mx, ++cnt[(unsigned char)s[r]]);
            while(r-l+1-mx>k){ cnt[(unsigned char)s[l]]--; l++; }
            best=max(best,r-l+1);
        }
        return best;
    }
};
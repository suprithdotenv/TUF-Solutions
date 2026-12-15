class Solution{
public:
    string longestCommonPrefix(vector<string>& str){
        if(str.empty()) return "";
        string p = str[0];
        for(size_t i=1;i<str.size();i++){
            size_t j=0;
            while(j<p.size() && j<str[i].size() && p[j]==str[i][j]) j++;
            p = p.substr(0,j);
            if(p.empty()) break;
        }
        return p;
    }
};
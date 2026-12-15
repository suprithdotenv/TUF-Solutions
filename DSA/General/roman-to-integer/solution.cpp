class Solution {
public:
    int romanToInt(string s) {
        auto v=[](char c){switch(c){case 'I':return 1;case 'V':return 5;case 'X':return 10;case 'L':return 50;case 'C':return 100;case 'D':return 500;case 'M':return 1000;}return 0;};
        int res=0,n=s.size();
        for(int i=0;i<n;i++){
            int a=v(s[i]);
            if(i+1<n && a<v(s[i+1])) res-=a; else res+=a;
        }
        return res;
    }
};
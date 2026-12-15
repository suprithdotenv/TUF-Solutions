class Solution {
    long long lin(vector<int>& a,int l,int r){
        long long p2=0,p1=0;
        for(int i=l;i<=r;i++){long long c=max(p1,p2+a[i]);p2=p1;p1=c;}
        return p1;
    }
public:
    int houseRobber(vector<int>& money) {
        int n=money.size();
        if(n==1) return money[0];
        return (int)max(lin(money,0,n-2),lin(money,1,n-1));
    }
};
class Solution {
public:
   long long ms(vector<int>& a, vector<int>& tmp, int l, int r){
       if(r-l<=1) return 0; int m=(l+r)/2; long long c=ms(a,tmp,l,m)+ms(a,tmp,m,r);
       int i=l,j=m,k=l;
       while(i<m&&j<r){ if(a[i]<=a[j]) tmp[k++]=a[i++]; else { c+=m-i; tmp[k++]=a[j++]; } }
       while(i<m) tmp[k++]=a[i++]; while(j<r) tmp[k++]=a[j++];
       for(int t=l;t<r;t++) a[t]=tmp[t];
       return c;
   }
   long long int numberOfInversions(vector<int> nums) {
       vector<int> tmp(nums.size()); return ms(nums,tmp,0,nums.size());
    }
};
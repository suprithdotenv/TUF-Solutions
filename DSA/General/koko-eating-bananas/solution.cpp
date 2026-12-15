class Solution {
public:
    int minimumRateToEatBananas(vector<int> nums, int h) {
        long long lo=1,hi=*max_element(nums.begin(),nums.end());
        while(lo<hi){
            long long mid=lo+(hi-lo)/2, hrs=0;
            for(int x:nums){ hrs+=(x+mid-1)/mid; if(hrs>h) break; }
            if(hrs<=h) hi=mid; else lo=mid+1;
        }
        return (int)lo;
    }
};
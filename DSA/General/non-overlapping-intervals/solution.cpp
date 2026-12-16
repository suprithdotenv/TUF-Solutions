class Solution {
public:
    int MaximumNonOverlappingIntervals(vector<vector<int>> Intervals) {
        if(Intervals.empty()) return 0;
        sort(Intervals.begin(), Intervals.end(), [](const vector<int>&a,const vector<int>&b){return a[1]<b[1];});
        int cnt=1; int end=Intervals[0][1];
        for(size_t i=1;i<Intervals.size();i++) if(Intervals[i][0]>=end){cnt++; end=Intervals[i][1];}
        return (int)Intervals.size()-cnt;
    }
};
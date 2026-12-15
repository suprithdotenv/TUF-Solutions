class Solution{
public:
    int findMaximumCookieStudents(vector<int>& Student, vector<int>& Cookie){
        sort(Student.begin(),Student.end());
        sort(Cookie.begin(),Cookie.end());
        int i=0,j=0,n=Student.size(),m=Cookie.size();
        while(i<n && j<m){
            if(Cookie[j]>=Student[i]) i++;
            j++;
        }
        return i;
    }
};
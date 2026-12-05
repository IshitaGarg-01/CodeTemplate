#include<bits/stdc++.h>
using namespace std;

/*

you want to do the work on its deadline
given deadline of a work and profit.
sort on the basis of profit
make a array of time
and palce the job in the time box, if already occupied go before it.

*/

bool cmp(pair<int,int>a,pair<int,int>b){
    return a.second>b.second;
}

int jobsequencing(vector<pair<int,int>>jobs){
    sort(jobs.begin(),jobs.end(),cmp);
    int ans=0;
    int time[100000]={0};

    for(int i=0;i<jobs.size();i++){
        int deadline=jobs[i].first;
        int profit=jobs[i].second;
        for(int j=deadline;j>=1;j--){
            if(time[j]==0){
                time[j]=1;
                ans+=profit;
            }
        }
    }
    return ans;
}

int main(){
    int n;
    cin>>n;
    vector<pair<int,int>>jobs(n);
    for(int i=0;i<n;i++){
        cin>>jobs[i].first>>jobs[i].second;
    }
    cout<<jobsequencing(jobs)<<endl;
    return 0;
}
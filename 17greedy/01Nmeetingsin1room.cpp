#include<bits/stdc++.h>
using namespace std;

/*

given start time and end time

what you want is have meetings that end early
so sort according to end time, and set a limit that will determine room is being used
and check for next meeting if it is starting after the limit.

*/

bool cmp(pair<int,int>a,pair<int,int>b){
    return a.second<b.second;
}

vector<int> meetingsin1room(vector<pair<int,int>>meetings){
    sort(meetings.begin(),meetings.end(),cmp);
    int limit=meetings[0].second;
    vector<int>ans;
    ans.push_back({meetings[0].first,meetings[0].second});
    for(int i=1;i<meetings.size();i++){
        if(meetings[i].first>=limit){
            limit=meetings[i].second;
            ans.push_back({meetings[i].first,meetings[i].second});
        }
    }
    return ans;
}

int main(){
    int n;
    cin>>n;
    vector<pair<int,int>>meetings(n);
    for(int i=0;i<n;i++){
        cin>>meetings[i].first>>meetings[i].second;
    }
    vector<int>ans=meetingsin1room(meetings);
    for(int i=0;i<ans.size();i++){
        cout<<ans[i].first<<" "<<ans[i].second<<endl;
    }
    cout<<endl;
    return 0;
}
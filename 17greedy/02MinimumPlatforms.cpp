#include<bits/stdc++.h>
using namespace std;

/*
given arrival and departure time,
mark every element A or D,
sort them and increase ct if A or decrease if D.
ans the maximum ct
*/

bool cmp(pair<int,char>a,pair<int,char>b){
    return a.first<b.first;
}
int minimumplatforms(vector<pair<int,char>>trains){
    sort(trains.begin(),trains.end(),cmp);
    int ct=0;
    int ans=0;
    for(int i=0;i<trains.size();i++){
        if(trains[i].second=='A'){
            ct++;
        }
        else{
            ct--;
        }
        ans=max(ans,ct);
    }
    return ans;
}

int main(){
    int n;
    cin>>n;
    vector<pair<int,char>>trains;
    for(int i=0;i<n;i++){
        int x,y;
        cin>>x>>y;
        trains.push_back({x,'A'});
        trains.push_back({y,'D'});
    }
    sort(trains.begin(),trains.end());
    cout<<minimumplatforms(trains)<<endl;
    return 0;
}

/*
5
900 910
940 1200
950 1120
1100 1130
1500 1900
*/
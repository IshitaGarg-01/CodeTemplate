#include<bits/stdc++.h>
using namespace std;

// it is just the dijkstra but we don't carry the process if we have reached the node once.
const int N=1e6;
int n,e;
bool vis[N];
int minimumspanningtree(vector<pair<int,int>>g[]){
    priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>q;
    q.push({0,1});
    int sum=0;

    while(!q.empty()){
        auto curr=q.top();
        q.pop();
        int curr_v=curr.second;
        int curr_wt=curr.first;

        if(vis[curr_v]==1){
            continue;
        }

        vis[curr_v]=1;
        sum+=curr_wt;
        for(auto it:g[curr_v]){
            int child=it.first;
            int wt=it.second;

            if(!vis[child]){
                q.push({wt,child});
            }
        }
    }
    return sum;
}

int main(){
    cin>>n>>e;
    vector<pair<int,int>>g[n+1];
    for(int i=0;i<e;i++){
        int x,y,wt;
        cin>>x>>y>>wt;
        g[x].push_back({y,wt});
        g[y].push_back({x,wt});
    }


}
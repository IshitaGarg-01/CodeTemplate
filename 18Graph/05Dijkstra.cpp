#include<bits/stdc++.h>
using namespace std;


/////////////////////////// does not works with negative weights
const int N=1e6;
int n,e;
bool vis[N];
int dist[N];
int par[N];     // to find the shortest "path"

int ways[N];    // to find the number of ways using dijkstra

void dijkstra(int sr,vector<pair<int,int>>g[]){
    priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>q;
    dist[sr]=0;
    q.push({0,sr});

    ways[sr]=1;
    while(!q.empty()){
        int curr_dist=q.top().first;
        int curr=q.top().second;
        q.pop();
        if(vis[curr]==1){
            continue;
        }
        vis[curr]=1;
        for(auto it:g[curr]){
            int child=it.first;
            int wt=it.second;
            if(dist[curr]+wt<dist[child]){
                dist[child]=dist[curr]+wt;
                par[child]=curr;
                q.push({dist[child],child});
                ways[child]=ways[curr];
            }

            else if(dist[curr]+wt==dist[child]){
                ways[child] = ways[child]+ways[curr];
            }
        }
    }
}

/////////////// important
/*
incase if a limit of k stops is given 
take stops as a priority not the distance
watchhhh cheapest flight with k stops video
*/

int main(){
    cin>>n>>e;
    vector<pair<int,int>>g[n+1];
    for(int i=0;i<e;i++){
        int x,y,wt;
        cin>>x>>y>>wt;
        g[x].push_back({y,wt});
        g[y].push_back({x,wt});
    }
    for(int i=1;i<=n;i++){
        if(dist[i]==1e9){
            dijkstra(i,g);
        }
    }
    int start,end;
    cin>>start,end;
    int curr=end;
    vector<int>path;
    while(par[curr]!=start){
        path.push_back(curr);
        curr=par[curr];
    }
}
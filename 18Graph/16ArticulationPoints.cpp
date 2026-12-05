/*

Articulation Points are the vertices which when removed, increases the number of connected components in the graph.
just like spof.

we can use dfs to find the articulation points.
in dfs, we will keep track of the time of entry of the node (discovery time) and the lowest time of entry of the node (lowest discovery time of all the nodes reachable from the node).

if the lowest discovery time of all the nodes reachable from the node is greater than the discovery time of the node, then the node is an articulation point.
*/

#include<bits/stdc++.h>
using namespace std;

void dfs(int node, vector<int>g[], vector<int>&vis, vector<int>&disc, vector<int>&low, int parent, vector<int>&articulation, int &time){
    vis[node]=1;
    disc[node]=time++;
    low[node]=disc[node];
    int child_count=0;
    for(auto child:g[node]){
        if(vis[child]==0){
            child_count++;
            dfs(child,g,vis,disc,low,node,articulation,time+1);

            low[node]=min(low[node],low[child]);

            // check if the node is not root, (it doesn't work for root)
            if(low[child]>=disc[node] && parent!=-1){
                articulation[node]=1;
            }
        }
        else if(child!=parent){
            // for back edges
            low[node]=min(low[node],disc[child]);
        }
    }

    if(parent==-1 && child_count>1){
        articulation[node]=1;
    }
}

int main(){
    cin>>n>>e;
    vector<int>g[n+1];
    for(int i=0;i<e;i++){
        int x,y;
        cin>>x>>y;
        g[x].push_back(y);
        g[y].push_back(x);
    }

    // for brute force, do dfs again and again, after removing each node, and check if the number of connected components increases.


    vector<int>vis(n+1,0);
    vector<int>disc(n+1,0);
    vector<int>low(n+1,0);
    vector<int>articulation(n+1,0);

    int time=0;
    for(int i=1;i<=n;i++){
        if(vis[i]==0){
            dfs(i,g,vis,disc,low,-1,articulation,time);
        }
    }
    for(int i=1;i<=n;i++){
        if(articulation[i]==1){
            cout<<i<<" ";
        }
    }
    cout<<endl;
}
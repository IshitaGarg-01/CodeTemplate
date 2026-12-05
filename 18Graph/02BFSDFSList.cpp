#include<bits/stdc++.h>
using namespace std;

const int N=1e6;
int n,e;
bool vis[N];
int dist[N];

void dfs(int node,vector<int>g[]){
    vis[node]=1;
    for(auto child:g[node]){
        if(vis[child]==1){
            continue;
        }
        dfs(child,g);
    }
}

void bfs(int sr,vector<int>g[]){
    queue<int>q;
    q.push(sr);
    // dist[sr]=0;
    while(!q.empty()){
        int curr=q.front();
        q.pop();
        vis[curr]=1;
        for(auto child:g[curr]){
            if(vis[child]==1){
                continue;
            }
            // if(dist[curr]+1<dist[child]){
                // dist[child]=dist[curr]+1;
                q.push(child);
            // }
        }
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
    for(int i=0;i<N;i++){
        dist[i]=1e9;
    }
    int ct=0;
    for(int i=1;i<=n;i++){ 
        if(vis[i]==0){
            bfs(i,g);
            ct++;
        }
    }
    cout<<ct<<endl;
}
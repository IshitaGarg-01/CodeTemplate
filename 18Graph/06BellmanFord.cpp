#include<bits/stdc++.h>
using namespace std;

// workds with negative weightss
int n,e;
const int N=1e6;
int dist[N];
bool bellmanFord(int sr,vector<vector<int>>edges){
    dist[sr]=0;
    for(int i=0;i<n-1;i++){
        for(auto it:edges){
            int u=it[0];
            int v=it[1];
            int wt=it[2];
            if(dist[u]!=1e9 && dist[u]+wt<dist[v]){
                dist[v]=dist[u]+wt;
            }
        }
    }

    bool flag=0;
    for(auto it:edges){
        int u=it[0];
        int v=it[1];
        int wt=it[2];
        if(dist[u]!=1e9 && dist[u]+wt<dist[v]){
            flag=1;
            break;
        }
    }
    return flag;    /// detected a negative cycle
}

int main(){
    for(int i=0;i<N;i++){
        dist[i]=1e9;
    }
}
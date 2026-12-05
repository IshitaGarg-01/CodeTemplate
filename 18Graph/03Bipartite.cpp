#include<bits/stdc++.h>
using namespace std;

int n,e;
const int N=1e6;
// bool vis[N];
int col[N];

bool dfs_bipartite(int i,vector<int>g[],int colornum){
    // vis[i]=1;
    col[i]==colornum;
    for(auto child:g[i]){
        if(col[child]==-1){
            if(dfs_bipartite(child,g,!colornum)==0){
                return false;
            }
        }
        else if(col[child]==colornum){
            return false;
        }
    }
    return true;
}

bool bfs_bipartite(int sr,vector<int>g[]){
    queue<int>q;
    q.push(sr);
    col[sr]=0;
    while(!q.empty()){
        int curr=q.front();
        q.pop();
        for(auto child:g[curr]){
            if(col[child]==-1){
                col[child]=!col[curr];
                q.push(child);
            }
            else if(col[child]==col[curr]){
                return false;
            }
        }
    }
    return true;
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
        col[i]=-1;
    }
    for(int i=1;i<=n;i++){
        if(col[i]==-1){
            cout<<dfs_bipartite(i,g,0)<<endl;
        }
    }
    for(int i=1;i<=n;i++){
        cout<<col[i]<<" ";
    }
    cout<<endl;
}
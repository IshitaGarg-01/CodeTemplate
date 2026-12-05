#include<bits/stdc++.h>
using namespace std;

const int N=1e6;
int n,e;
bool vis[N];
int indg[N];
void dfs(int i,vector<int>g[],stack<int>&st){
    vis[i]=1;
    for(auto child:g[i]){
        if(vis[i]==0){
            continue;
        }
        dfs(child,g,st);
    }
    st.push(i);
}

bool bfs(vector<int>g[],vector<int>&ans){
    queue<int>q;
    for(int i=1;i<=n;i++){
        if(indg[i]==0){
            q.push(i);
        }
    }

    while(!q.empty()){
        int curr=q.front();
        q.pop();
        ans.push_back(curr);
        for(auto child:g[curr]){
            indg[child]--;
            if(indg[child]==0){
                q.push(child);
            }
        }
    }
    
    return ans.size()==n;

}

int main(){
    cin>>n>>e;
    vector<int>g[n+1];
    for(int i=0;i<e;i++){
        int x,y;
        cin>>x>>y;
        g[x].push_back(y);
        indg[y]++;
    }
    stack<int>st;
    for(int i=1;i<=n;i++){
        if(vis[i]==0){
            dfs(i,g,st);
        }
    }
    vector<int>ans;
    for(int i=0;i<n;i++){
        ans.push_back(st.top());
        st.pop();
    }
}
#include<bits/stdc++.h>
using namespace std;

int n,e;
const int N=1e6;
int depth[N];
int height[N];
int parent[N];
vector<int>g[N];

void dfs(int vertex,int par=0){
    parent[vertex]=par;
    LCA_sparse[vertex][0]=par;
    for(auto child:g[vertex]){
        if(child==par){
            continue;
        }

        // depth is calculated from the root
        depth[child]=depth[vertex]+1;

        dfs(child,vertex);

        // height is calculated from the leaves
        height[vertex]=max(height[child]+1,height[vertex]);
    }
}

int daimeter(){
    dfs(1);
    int max_depth=-1;
    int mx_d_node=-1;
    for(int i=1;i<=n;i++){
        if(max_depth<depth[i]){
            max_depth=depth[i];
            mx_d_node=i;
        }
        depth[i]=0;
    }

    dfs(mx_d_node);
    int daimeter=-1;
    for(int i=1;i<=n;i++){
        if(daimeter<depth[i]){
            daimeter=depth[i];
        }
    }
    return daimeter;
}

bool vis[N];
vector<int>level(N);
// bfs
void bfs(int source){
    queue<int>q;
    q.push(source);
    vis[source]=1;
    while(!q.empty()){
        int curr_vertex=q.front();
        q.pop();
        for(auto child:g[curr_vertex]){
            if(vis[child]==true) continue;
            q.push(child);
            vis[child]=true;
            level[child]=level[curr_vertex]+1;
        }
    }
}

vector<int> path(int v){
    dfs(1);
    vector<int>ans;
    while(v!=0){
        ans.push_back(v);
        v=parent[v];
    }
    reverse(ans.begin(),ans.end());
    return ans;
}


// naive method
int LCA(int i,int j){
    vector<int>a=path(i);
    vector<int>b=path(j);
    int lca;
    for(int i=0;i<min(a.size(),b.size());i++){
        if(a[i]==b[i]){
            lca=a[i];
        }
        else{
            break;
        }
    }
    return lca;
}

// better method using bfs
int lca(int a,int b){
    if(level[a]<level[b]){
        swap(a,b);
    }
    int diff = level[a]-level[b];
    while(diff>0){
        a=parent[a];
        diff--;
    }

    while(a!=b){
        a=parent[a];
        b=parent[b];
    }
    return a;
}

//lastly using binary lifting
const int maxN=log2(N);
vector<vector<int>>LCA_sparse(N,vector<int>(maxN));
void init(){
    dfs(1);
    for(int j=1;j<maxN;j++){
        for(int i=1;i<N;i++){
            if(LCA_sparse[i][j-1]!=-1){
                int par=LCA_sparse[i][j-1];      // 2^(j)th parent;
                LCA_sparse[i][j]=LCA_sparse[par][j-1];       
            }
        }
    }
}
int lca_binarylifting(int a,int b){
    if(level[a]<level[b]){
        swap(a,b);
    }
    int diff=level[a]-level[b];
    while(diff>0){
        int i=log2(diff);             // power of first bit in binary form ex for diff=13, 1101, i=3;
        a=LCA_sparse[a][i];
        diff-=(1<<i);
    }

    if(a==b) return a;

    for(int i=maxN;i>=0;i--){
        if(LCA_sparse[a][i]!=0 && LCA_sparse[a][i]!=LCA_sparse[b][i])
            a = LCA_sparse[a][i],b=LCA_sparse[b][i];
    }

    return parent[a];
}

int main(){

}
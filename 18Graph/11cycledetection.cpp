#include<bits/stdc++.h>
using namespace std;

/* undirected graphs can easily be detected of having a cycle 
just have a vis array and par, and check if we vis a node again or not
*/

// for directed graph
int n,e;
const int N=1e6;
bool vis[N];
bool pathvis[N];
bool findloop(int i,vector<int>g[]){
    vis[i]=1;
    pathvis[i]=1;
    for(auto child:g[i]){
        if(vis[child]!=1){
            if(findloop(child,g)==true){
                return true;
            }
        }
        else if(pathvis[child]==1){             // no worries about if child == par bcz that will be counted as a cycle in directed graph
            return true;
        }
    }
    pathvis[i]=0;
    return false;
}

// with bfs we can do that by topo sort

int main(){
    
}
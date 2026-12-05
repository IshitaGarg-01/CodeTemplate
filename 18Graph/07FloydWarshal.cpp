#include<bits/stdc++.h>
using namespace std;

const int N=1e3;
vector<vector<int>>dist(N,vector<int>(N,0));
int n,e;
void floydwarshal(vector<vector<int>>edges){
    bool flag=1;
    for(int k=1;k<=n;k++){
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                if(dist[i][k]!=INT_MAX && dist[k][j]!=INT_MAX){
                    dist[i][j]=min(dist[i][j],dist[i][k]+dist[k][j]);
                    // check for negative weighted loops
                    if(i==j && dist[i][j]<0){
                        flag=0;
                        //negativecycle
                    }
                }
            }
        }
    }
}

int main(){
    cin>>n>>e;
    for(int i=0;i<e;i++){
        int x,y,wt;
        cin>>x>>y>>wt;
        dist[x][y]=wt;    // can do for undirected as well
    }
}
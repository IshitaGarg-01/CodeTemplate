#include<bits/stdc++.h>
using namespace std;

vector<pair<int,int>>movements={
    {1,0},
    {-1,0},
    {0,1},
    {0,-1}
};

const int N=1e3;
int n,m;
vector<vector<int>>vis(N,vector<int>(N,0));
bool isvalid(int i,int j){
    return (i>=0&&i<n) && (j>=0&&j<m);
}
void dfs(int i,int j,vector<vector<int>>grid){
    vis[i][j]=1;
    for(auto move:movements){
        int child_x=i+move.first;
        int child_y=j+move.second;
        if(!isvalid(child_x,child_y)){
            continue;
        }
        if(vis[child_x][child_y]==1){
            continue;
        }
        if(grid[child_x][child_y]==1){
            dfs(child_x,child_y,grid);
        }
    }
}

void bfs(int sr,int sc,vector<vector<int>>grid){
    queue<pair<int,int>>q;
    q.push({sr,sc});
    while(!q.empty()){
        pair<int,int> curr=q.front();
        q.pop();
        vis[curr.first][curr.second]=1;
        for(auto move:movements){
            int child_x=curr.first+move.first;
            int child_y=curr.second+move.second;
            if(!isvalid(child_x,child_y)){
                continue;
            }
            if(vis[child_x][child_y]==1){
                continue;
            }
            if(grid[child_x][child_y]==1){
                q.push({child_x,child_y});
            }
        }
    }
}

int main(){
    vector<vector<int>>grid={
        {0,1,1},
        {1,0,0},
        {1,1,1}
    };
    n=grid.size();
    m=grid[0].size();
    int ct=0;
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(grid[i][j]==1){
                if(vis[i][j]==0){
                    bfs(i,j,grid);
                    ct++;
                }
            }
        }
    }
    cout<<ct<<endl;
}
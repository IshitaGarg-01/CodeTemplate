#include<bits/stdc++.h>
using namespace std;

bool RIAMcheck(int i,int j,vector<vector<int>>&grid){
    int n=grid.size();
    int m=grid[0].size();

    return (i<n)&&(j<m)&&(grid[i][j]==1);
}

bool RIAM(int i,int j,vector<vector<int>>&grid,vector<vector<int>>&path){
    int n=grid.size();
    int m=grid[0].size();

    if(i==n-1&&j==m-1){
        path[i][j]=1;
        return 1;
    }
    if(RIAMcheck(i,j,grid)){
        path[i][j]=1;

        if(RIAM(i+1,j,grid,path)){
            return 1;
        }
        if(RIAM(i,j+1,grid,path)){
            return 1;
        }
        path[i][j]=0;
        return 0;
    }
    return 0;
}
vector<vector<int>> RatinaMaze(vector<vector<int>>grid){
    int n=grid.size();
    int m=grid[0].size();

    vector<vector<int>>path(n,vector<int>(m,0));

    cout<<RIAM(0,0,grid,path)<<endl;

    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            cout<<path[i][j]<<" ";
        }
        cout<<endl;
    }
    return path;
}

void helper(int i,vector<int>&arr, vector<vector<int>>&ans){
    if(i==arr.size()){
        ans.push_back(arr);
        return;
    }
    for(int j=i;j<arr.size();j++){
        swap(arr[i],arr[j]);
        helper(i+1,arr,ans);
        swap(arr[i],arr[j]);
    }
}
void helperNonDistinct(int i, vector<int>arr,vector<vector<int>>&ans){
    if(i==arr.size()){
        ans.push_back(arr);
        return;
    }
    for(int j=i;j<arr.size();j++){
        if(j!=i && arr[i]==arr[j]){
            continue;
        }
        swap(arr[i],arr[j]);        
        helperNonDistinct(i+1,arr,ans);
    }
}
void permute(vector<int>arr){
    vector<vector<int>>ans;
    helperNonDistinct(0,arr,ans);

    for(auto arr:ans){
        for(auto i:arr){
            cout<<i<<" ";
        }
        cout<<endl;
    }
}

bool NQueencheck(int x,int y,vector<vector<int>>grid){
    int n=grid.size();
    for(int i=0;i<x;i++){
        if(grid[i][y]==1){
            return 0;
        }
    }
    int i=x,j=y;
    while(i>=0 && j>=0){
        if(grid[i][j]==1){
            return 0;
        }
        i--;
        j--;
    }
    i=x,j=y;
    while(i>=0 && j<n){
        if(grid[i][j]==1){
            return 0;
        }
        i--;
        j++;
    }
    return 1;
}
void NQueenhelper(int i,vector<vector<int>>grid,vector<vector<vector<int>>>&ans){
    int n=grid.size();
    if(i==n){
        ans.push_back(grid);
        return;
    }
    for(int j=0;j<n;j++){
        if(NQueencheck(i,j,grid)==0){
            continue;
        }
        grid[i][j]=1;
        NQueenhelper(i+1,grid,ans);
        grid[i][j]=0;
    }
}
void NQueen(int n){
    vector<vector<vector<int>>>ans;
    vector<vector<int>>grid(n,vector<int>(n,0));

    NQueenhelper(0,grid,ans);
    for(auto a:ans){
        for(auto arr:a){
            for(auto i:arr){
                cout<<i<<" ";
            }
            cout<<endl;
        }
        cout<<endl;
    }
}

int main(){
    // vector<vector<int>>grid={{1,0,1,0,1},
    //                          {1,1,1,1,1},
    //                          {0,1,0,1,0},
    //                          {1,0,0,1,1},
    //                          {1,1,1,0,1}};
    // RatinaMaze(grid);

    // permute({1,2,2});
    NQueen(10);
}
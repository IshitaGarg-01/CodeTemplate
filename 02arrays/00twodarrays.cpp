#include<bits/stdc++.h>
using namespace std;

int main(){
    int n,m;
    cin>>n>>m;
    int arr[n][m];

    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            cin>>arr[i][j];
        }
    }

    int ans[n*m]={0};
    int ct=0;

    int row_st=0,row_end=n-1,col_st=0,col_end=m-1;

    while(row_st<=row_end && col_st<=col_end){
        for(int i=col_st;i<=col_end;i++){
            ans[ct]=arr[row_st][i];
            ct++;
        }
        for(int i=row_st+1;i<=row_end;i++){
            ans[ct]=arr[i][col_end];
            ct++;
        }
        for(int i=col_end-1;i>=col_st;i--){
            ans[ct]=arr[row_end][i];
            ct++;
        }
        for(int i=row_end-1;i>=row_st+1;i--){
            ans[ct]=arr[i][col_st];
            ct++;
        }
        row_st++;
        row_end--;
        col_st++;
        col_end--;
    }
    for(int i=0;i<n*m;i++){
        cout<<ans[i]<<" ";
    }
}
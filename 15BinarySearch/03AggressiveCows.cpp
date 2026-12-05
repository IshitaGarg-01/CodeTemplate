#include<bits/stdc++.h>
using namespace std;

bool check(int arr[],int n,int k,int limit){
    int ct=1;
    int j=0;
    for(int i=1;i<n;i++){
        if(arr[i]-arr[j]>=limit){
            ct++;
            j=i;
        }
    }
    return (ct>=k)?1:0;
}
int aggcows(int arr[],int n,int k){
    int l=0;
    int r=1e9+7;
    int ans=0;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(check(arr,n,k,mid)){
            ans=mid;
            l=mid+1;
        }
        else{
            r=mid-1;
        }
    }
    return ans;
}

int main(){

}
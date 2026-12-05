#include<bits/stdc++.h>
using namespace std;

/*
increase the window if ct0<=k
or decrease if >k
*/
int maxcons1s(vector<int>arr,int k){
    int n=arr.size();
    int i=0,j=0;
    int ct0=0;
    int ans=0;
    while(j<n){
        if(arr[j]==1){
            j++;
        }
        else{
            if(ct0>=k){
                if(arr[i]==0){
                    ct0--;
                }
                i++;
            }
            else{
                ct0++;
                j++;
            }
        }
        ans=max(ans,j-i);
    }
    return ans;
}

int main(){
    vector<int>a={0,1,0,0,1,1,1,1,0,1,0,1};
    cout<<maxcons1s(a,2);
}
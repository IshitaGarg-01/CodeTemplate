#include<bits/stdc++.h>
using namespace std;

// given arr[n]-> piles of bananas and h hours to eat them all without fractional approach
// find the speed k -> bananas/hours
// limit for k will be 1 to max(arr) because all of the greater speeds will give same hours
// ex -> pile = 3, speed = 2, hours --> 2;
// we will have to minimize the speed, so we can maximize the time taken
int check(int arr[],int n,int h,int k){
    int t=0;
    for(int i=0;i<n;i++){
        t+=(arr[i]/k);
        if(arr[i]%k!=0){
            t++;
        }
    }
    return (t<=h)?1:0;
}
int kokobananaspeed(int arr[],int n,int h){
    int l=1,r=*max_element(arr,arr+n);
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(check(arr,n,h,mid)){
            ans=mid;
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    return ans;
}

/*
flower blooming problem
*/
int canwemakebqus(int arr[],int n,int m,int k,int days){
    int bloomed[n]={0};
    for(int i=0;i<n;i++){
        if(arr[i]<=days){
            bloomed[i]=1;
        }
    }
    int ct=0;
    int i=0;
    while(i<n){
        bool flag=1;
        int j;
        for(j=i;j<min(k,n);j++){
            if(arr[j]==0){
                flag=0;
            }
        }
        if(flag){
            ct++;
            i=j;
        }
        else{
            i++;
        }
    }
    return (ct>=m)?1:0;
}
int mindaystobqu(int arr[],int n,int m,int k){
    int l=0,r=*max_element(arr,arr+n);
    int ans=-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(canwemakebqus(arr,n,m,k,mid)){
            ans=mid;
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    return ans;
}

/*

*/

int main(){

}
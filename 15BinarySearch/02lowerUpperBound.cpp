#include<bits/stdc++.h>
using namespace std;

// finding arr[index] >= element
// smallest >= 
int lowerBound(int arr[],int n,int key){
    int l=0,r=n-1;
    int ans=0;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[mid]>=key){
            ans=mid;
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    return ans;
}

// finding arr[index] just > element
// smallest arr[idx] > element
int upperBound(int arr[],int n,int key){
    int l=0,r=n-1;
    int ans=0;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[mid]>key){
            ans=mid;
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    return ans;
}

int main(){

}
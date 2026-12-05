#include<bits/stdc++.h>
using namespace std;

int peak(int arr[],int n){
    if(arr[0]>arr[1]){
        return 0;
    }
    if(arr[n-1]>arr[n-2]){
        return n-1;
    }
    int l=1,r=n-2;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[mid]>arr[mid-1] && arr[mid]>arr[mid+1]){
            return mid;
        }
        else if(arr[mid]>arr[mid-1] && arr[mid]<arr[mid+1]){
            l=mid+1;
        }
        else{         // it works for even cases like 1 5 1 2 1
            r=mid-1;
        }
    }
    return -1;
}

int main(){
    
}
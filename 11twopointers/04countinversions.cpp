#include<bits/stdc++.h>
using namespace std;

int merge(int arr[],int l,int mid,int r){
    int ct=0;
    int j=mid+1;
    for(int i=l;i<=mid;i++){
        while(j<=r && arr[i]>2*arr[j]){
            j++;
        }
        ct+=j-(mid+1);
    }

    vector<int>temp;
    int i=l,j=mid+1;
    while(i<=mid && j<=r){
        if(arr[i]<=arr[j]){
            temp.push_back(arr[i]);
            i++;
        }
        else{
            temp.push_back(arr[j]);
            j++;
        }
    }
    while(i<=mid){
        temp.push_back(arr[i]);
        i++;
    }
    while(j<=r){
        temp.push_back(arr[j]);
        j++;
    }
    for(int i=l;i<=r;i++){
        arr[i]=temp[i-l];
    }
    return ct;
}

int mergesort(int arr[],int l,int r){
    int mid=(l+r)/2;
    int ans=mergesort(arr,l,mid);
    ans+=mergesort(arr,mid+1,r);
    ans+=merge(arr,l,mid,r);
    return ans;
}

int countinversion(int arr[],int n){
    return mergesort(arr,0,n-1);
}

int main(){

}
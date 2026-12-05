#include<bits/stdc++.h>
using namespace std;

bool binarysearch(int arr[],int n,int key){
    int l=0;
    int r=n-1;

    while(l<=r){
        int m=l+(r-l)/2;

        if(arr[m]==key){
            return 1;
        }
        else if(arr[m]<key){
            l=m+1;
        }
        else{
            r=m-1;
        }
    }
    return 0;
}

int main(){
    int arr[5]={1,2,3,4,5};

    cout<<binarysearch(arr,5,1);

}
#include<bits/stdc++.h>
using namespace std;

/*
we can also find rightmost and leftmost, by just 
storing the result index we find, and updating left or right
*/
bool search(int arr[],int n,int key){
    int l=0,r=n-1;
    while(l<=r){
        int mid=l+(r-l)/2;
        if(arr[mid]==key){
            return 1;
        }
        else if(arr[mid]>key){
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    return 0;
}

int main(){
    
}
#include<bits/stdc++.h>
using namespace std;

// two sum
// get all sums and check if the sum is equal to k
// sort the array and place two pointers
bool twosum(int arr[],int n,int k){
    sort(arr,arr+n);

    int i=0,j=n-1;

    while(i<j){
        int x=arr[i]+arr[j];
        if(x==k){
            return 1;
        }
        else if(x<k){
            i++;
        }
        else{
            j--;
        }
    }
    return 0;
}

int main(){

}
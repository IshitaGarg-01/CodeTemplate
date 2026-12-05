#include<bits/stdc++.h>
using namespace std;

/*

Since we have understood the heapify function, we can use it to sort the array.
first heapify the array,
keep on poping the root, but don't delete the element, just swap it with the last element.
and decrease the size of the array.
then heapify the remaining array. (just like we did in pop function)
keep on doing this until the array is sorted.

*/
void heapify(int arr[],int n){
    // small optimization, here we skip checking for leaf elements
    // because they don't have any childs
    for(int i=n/2;i>=0;i--){
        int curr=i;
        while(curr<n){
            int maxchildidx;
            if(2*curr+1>=n){
                break;
            }
            else if(2*curr+1==n-1){
                maxchildidx=2*curr+1;
            }
            else if(arr[2*curr+1]>arr[2*curr+2]){
                maxchildidx=2*curr+1;
            }
            else{
                maxchildidx=2*curr+2;
            }
            if(arr[curr]<arr[maxchildidx]){
                swap(arr[curr],arr[maxchildidx]);
                curr=maxchildidx;
            }
            else{
                break;
            }
        }
    }
}
void heapsort(int arr[],int n){
    heapify(arr,n);
    for(int i=n-1;i>=0;i--){
        // swap the root with the last element
        swap(arr[0],arr[i]);

        // after swaping, the smallest element will the top one,
        // so we decrease 0th element's level again, and the size of the array will be decreasing with i
        int curr=0;
        while(curr<i){
            int maxchildidx;
            if(2*curr+1>=i){
                break;
            }
            else if(2*curr+1==i-1){
                maxchildidx=2*curr+1;
            }
            else if(arr[2*curr+1]>arr[2*curr+2]){
                maxchildidx=2*curr+1;
            }
            else{
                maxchildidx=2*curr+2;
            }
            if(arr[curr]<arr[maxchildidx]){
                swap(arr[curr],arr[maxchildidx]);
                curr=maxchildidx;
            }
            else{
                break;
            }
        }
    }
}

int main(){
    int arr[]={10,9,8,7,6,5,4,3,2,1};
    int n=sizeof(arr)/sizeof(arr[0]);
    heapsort(arr,n);
    for(int i=0;i<n;i++){
        cout<<arr[i]<<" ";
    }
    cout<<endl;
    return 0;
}
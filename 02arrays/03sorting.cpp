#include<bits/stdc++.h>
using namespace std;

void selectionSort(int arr[],int n){      // find the minimum in the unsorted array
    for(int i=0;i<n-1;i++){               // and swap it with the first element
        int mn=arr[i];
        int idx=i;
        for(int j=i+1;j<n;j++){
            if(arr[j]<mn){
                idx=j;
                mn=arr[j];
            }
        }
        swap(arr[i],arr[idx]);
    }
    // better method
    // for(int i=0;i<n-1;i++){
    //     for(int j=i+1;j<n;j++){
    //         if(arr[i]>arr[j]){
    //             swap(arr[i],arr[j]);
    //         }
    //     }
    // }
}

void bubbleSort(int arr[],int n){         // swap adjacent elements if in wrong order
    int i=1;                              // do it n times and skip the sorted part
    while(i<n){
        for(int j=0;j<n-i;j++){
            if(arr[j]>arr[j+1]){
                swap(arr[j],arr[j+1]);
            }
        }
        i++;
    }
}

void insertionSort(int arr[],int n){     // insert the element to its correct position
    for(int i=1;i<n;i++){                // in the sorted array
        int curr=arr[i];
        int j=i-1;
        while(arr[j]>curr && j>=0){
            arr[j+1]=arr[j];
            j--;
        }
        arr[j+1]=curr;
    }
}

void Merge(int arr[],int l,int mid,int r){
    int i=l;
    int j=mid+1;

    int temparr[r-l]={0};
    int k=0;
    while(i<=mid && j<=r){
        if(arr[i]<arr[j]){
            temparr[k++]=arr[i++];
        }
        else{
            temparr[k++]=arr[j++];
        }
    }
    while(i<=mid){
        temparr[k++]=arr[i++];
    }
    while(j<=r){
        temparr[k++]=arr[j++];
    }
    k=0;
    for(int x=l;x<=r;x++){
        arr[x]=temparr[k++];
    }
}
void MergeSorthelper(int arr[],int l,int r){
    if(l<r){
        int mid=l+(r-l)/2;
        MergeSorthelper(arr,l,mid);
        MergeSorthelper(arr,mid+1,r);
        Merge(arr,l,mid,r);
    }
}
void MergeSort(int arr[],int n){
    MergeSorthelper(arr,0,n-1);
}

int partition(int arr[],int l,int r){
    int pivot=arr[l];
    int i=l;
    int j=r;
    while(i<j){
        while(arr[i]<=pivot){
            i++;
        }
        while(arr[j]>pivot){
            j--;
        }
        if(i<j){
            swap(arr[i],arr[j]);
        }
    }
    swap(arr[l],arr[j]);
    return j;
}
void QuickSorthelper(int arr[],int l,int r){
    if(l<r){
        int pivot=partition(arr,l,r);
        QuickSorthelper(arr,l,pivot-1);
        QuickSorthelper(arr,pivot+1,r);
    }
}
void QuickSort(int arr[],int n){
    QuickSorthelper(arr,0,n-1);
}
// there is another way for partitioning, that is similar to move zeroes
int partitionv2(int arr[], int l, int r){
    // everything strictly before i is less than or equal to pivot.
    // we use this info to swap any element found less than or equal to pivot
    // after i using j. and swap that up.
    int pivot = arr[l];
    int i=l+1;
    int j=i;
    while(j<=r){
        if(arr[j]<=pivot){
            swap(arr[i],arr[j]);
            i++;
        }
        j++;
    }
    swap(arr[l],arr[i-1]);
    return i-1;
}

// count sort
// count and output

// DNF sort
void DNF(int arr[],int n){
    int l=0;
    int m=0;
    int h=n-1;
    for(int i=0;i<n;i++){
        if(arr[i]==0){
            swap(arr[l],arr[m]);
            l++;
            m++;
        }
        else if(arr[i]==1){
            m++;
        }
        else{
            swap(arr[m],arr[h]);
            h--;
        }
    }
}

void waveSort(int arr[],int n){
    for(int i=1;i<n;i+=2){
        if(arr[i]>arr[i-1]){
            swap(arr[i],arr[i-1]);
        }
        if(arr[i]>arr[i+1] && i<n-1){
            swap(arr[i],arr[i+1]);
        }
    }
}

void swapsort(vector<int>&A){
    int i=0;
    while(i<A.size()){
        if(A[i]!=i+1){
            if(A[A[i]-1]!=A[i]){
                swap(A[A[i]-1],A[i]);
            }
            else{
                i++;
            }
        }
        else{
            i++;
        }
    }
}

void countSort(vector<int>&arr){
    int n = arr.size();
    int k=arr[0];
    for(int i=0;i<n;i++){
        k=max(arr[i],k);
    }
    // count array storing frequency of elements
    int count[k+1]={0};
    for(int i=0;i<n;i++){
        count[arr[i]]++;
    }
    // making presum of count array
    for(int i=1;i<=k;i++){
        count[i]+=count[i-1];
    }
    // making a output array while decrementing the counts of
    // elements while traversing ing reverse direction
    int output[n];
    for(int i=n-1;i>=0;i--){
        output[--count[arr[i]]]=arr[i];
    }

    for(int i=0;i<n;i++){
        arr[i]=output[i];
    }
}

void countSortv2(vector<int>&arr, int placeval){
    int n= arr.size();
    vector<int>count(10,0);

    for(int i=0;i<n;i++){
        int curr=arr[i]/placeval;
        count[curr%10]++;
    }

    for(int i=1;i<10;i++){
        count[i]+=count[i-1];
    }

    vector<int>output(n);
    for(int i=n-1;i>=0;i--){
        int curr=arr[i]/placeval;
        output[--count[curr%10]]=arr[i];
    }
    for(int i=0;i<n;i++){
        arr[i]=output[i];
    }
}
void radixSort(vector<int>&arr){
    int n=arr.size();
    int k=arr[0];
    for(int i=0;i<n;i++){
        k=max(arr[i],k);
    }
    int placeval = 1;
    while(k/placeval>0){
        countSortv2(arr,placeval);
        placeval*=10;
    }
}

int main(){
    vector<int>arr;
    for(int i=0;i<5;i++){
        int x;
        cin>>x;
        arr.push_back(x);
    }
    radixSort(arr);
    for(int i=0;i<5;i++){
        cout<<arr[i]<<" ";
    }
}